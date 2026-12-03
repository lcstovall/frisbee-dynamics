"""Frisbee flight dynamics ODE and solver functions."""

import numpy as np
from .aerodynamics import lift_coeff, drag_coefficient, moment_coeff


def disc_normal(phi, theta, psi):
    """
    Return the disc's unit normal (nx, ny, nz) in Earth coordinates.
    
    Args:
        phi: Roll angle in radians
        theta: Pitch angle in radians
        psi: Yaw angle in radians
        
    Returns:
        Tuple of (nx, ny, nz) components of the disc normal vector
    """
    cphi, sphi = np.cos(phi), np.sin(phi)
    ctheta, stheta = np.cos(theta), np.sin(theta)
    cpsi, spsi = np.cos(psi), np.sin(psi)

    nx = cphi * stheta * cpsi + sphi * spsi
    ny = cphi * stheta * spsi - sphi * cpsi
    nz = cphi * ctheta
    return nx, ny, nz


def angle_terms(
    phi, theta, psi, dx, dy, dz, spin_rpm,
    disc_params,
):
    """
    Return disc-frame flow terms and the current angle of attack.
    
    Args:
        phi, theta, psi: Euler angles in radians
        dx, dy, dz: Velocity components in m/s
        spin_rpm: Spin rate in RPM (positive for counter-clockwise, negative for clockwise)
        disc_params: DiscParameters object with physical constants
        
    Returns:
        Tuple of (u, v, H, p3, alpha) where:
            - u, v: In-plane velocity components in disc frame
            - H: In-plane airspeed magnitude
            - p3: Precession rate parameter
            - alpha: Angle of attack in radians
    """
    nx, ny, nz = disc_normal(phi, theta, psi)

    cphi, sphi = np.cos(phi), np.sin(phi)
    ctheta, stheta = np.cos(theta), np.sin(theta)
    cpsi, spsi = np.cos(psi), np.sin(psi)

    # Resolve horizontal velocity along and across the yaw direction.
    forward = dx * cpsi + dy * spsi
    sideways = -dx * spsi + dy * cpsi

    u = ctheta * forward - stheta * dz
    v = sphi * (stheta * forward + ctheta * dz) + cphi * sideways
    w = dx * nx + dy * ny + dz * nz

    H = np.hypot(u, v)
    if H < 1e-8:
        raise ValueError("The in-plane airspeed is too small for the precession model.")

    alpha = -np.arctan2(w, H)
    q = 0.5 * disc_params.air_density * (dx**2 + dy**2 + dz**2)
    moment = q * disc_params.area * (2 * disc_params.radius) * moment_coeff(alpha)

    spin_omega = 2 * np.pi * spin_rpm / 60.0
    if abs(spin_omega) < 1e-8:
        raise ValueError("Spin rate must be nonzero for the precession model.")

    p3 = -moment / (spin_omega * (disc_params.inertia_plane - disc_params.inertia_normal))
    return u, v, H, p3, alpha


def velocity_derivatives(dx, dz, alpha, bank, disc_params):
    """
    Return xddot, yddot, and zddot using the current flow and bank.
    
    Args:
        dx, dz: Velocity components in m/s
        alpha: Angle of attack in radians
        bank: Bank angle in radians
        disc_params: DiscParameters object with physical constants
        
    Returns:
        Tuple of (xddot, yddot, zddot) acceleration components
    """
    k = disc_params.drag_factor(alpha, drag_coefficient)
    lift_factor = disc_params.lift_factor(lift_coeff)
    lift_accel = lift_factor * lift_coeff(alpha) * dx**2

    xddot = -k * dx**2
    yddot = lift_accel * np.sin(bank)
    zddot = lift_accel * np.cos(bank) - disc_params.gravity - k * dx * dz

    return xddot, yddot, zddot


def orientation_derivatives(phi, theta, u, v, H, p3):
    """
    Return phidot, thetadot, and psidot from the shared flow terms.
    
    Args:
        phi, theta: Roll and pitch angles in radians
        u, v: In-plane velocity components in disc frame
        H: In-plane airspeed magnitude
        p3: Precession rate parameter
        
    Returns:
        Tuple of (phidot, thetadot, psidot) angular velocity components
    """
    cos_theta = np.cos(theta)
    if abs(cos_theta) < 1e-8:
        raise ValueError("The current state reached an Euler-angle singularity.")

    sin_phi = np.sin(phi)
    rate = p3 / H

    phidot = rate * (u + v * sin_phi * np.tan(theta))
    thetadot = rate * v * np.cos(phi)
    psidot = rate * v * sin_phi / cos_theta

    return phidot, thetadot, psidot


def frisbee_feedback_ode(time, state, spin_rpm, disc_params):
    """
    Return derivatives for [x, y, z, dx, dy, dz, phi, theta, psi].
    
    This is the main ODE function for scipy.integrate.solve_ivp.
    
    Args:
        time: Current time (seconds), passed by ODE solver
        state: State vector [x, y, z, dx, dy, dz, phi, theta, psi]
        spin_rpm: Spin rate in RPM (positive for counter-clockwise)
        disc_params: DiscParameters object with physical constants
        
    Returns:
        State derivative vector
    """
    dx, dy, dz = state[3:6]
    phi, theta, psi = state[6:9]

    u, v, H, p3, alpha = angle_terms(
        phi, theta, psi, dx, dy, dz, spin_rpm,
        disc_params,
    )

    _, ny, nz = disc_normal(phi, theta, psi)
    if np.hypot(ny, nz) < 1e-8:
        raise ValueError("The disc normal has no usable projection onto the y-z plane.")
    bank = np.arctan2(ny, nz)

    xddot, yddot, zddot = velocity_derivatives(
        dx, dz, alpha, bank, disc_params
    )
    phidot, thetadot, psidot = orientation_derivatives(
        phi, theta, u, v, H, p3,
    )

    return np.array([
        dx, dy, dz,
        xddot, yddot, zddot,
        phidot, thetadot, psidot,
    ])
