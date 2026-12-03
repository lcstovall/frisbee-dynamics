"""Physics constants and parameters for frisbee flight."""

import numpy as np


class DiscParameters:
    """Physical parameters for a standard frisbee disc."""
    
    def __init__(
        self,
        air_density=1.040,
        radius=0.137,
        mass=0.175,
        gravity=9.81,
    ):
        """
        Initialize disc parameters.
        
        Args:
            air_density: Air density in kg/m^3 (default: standard 1.040)
            radius: Disc radius in meters (default: 0.137 m for standard)
            mass: Disc mass in kg (default: 0.175 kg)
            gravity: Gravitational acceleration in m/s^2 (default: 9.81)
        """
        self.air_density = air_density
        self.radius = radius
        self.mass = mass
        self.gravity = gravity
        
        self.area = np.pi * radius**2
        self.inertia_plane = mass * radius**2 / 4
        self.inertia_normal = mass * radius**2 / 2
    
    def drag_factor(self, alpha, drag_coefficient_fn):
        """
        Return the drag factor for a given angle of attack.
        
        Args:
            alpha: Angle of attack in radians
            drag_coefficient_fn: Function that computes drag coefficient from alpha
            
        Returns:
            Drag factor: 0.5 * rho * A * Cd / m
        """
        return 0.5 * self.air_density * self.area * drag_coefficient_fn(alpha) / self.mass
    
    def lift_factor(self, lift_coefficient_fn):
        """
        Return the lift factor (independent of velocity squared).
        
        Args:
            lift_coefficient_fn: Function that computes lift coefficient from alpha
            
        Returns:
            Lift factor: 0.5 * rho * A * Cl / m
        """
        return 0.5 * self.air_density * self.area / self.mass


# Predefined parameter sets for common discs
STANDARD_DISC = DiscParameters(
    air_density=1.040,
    radius=0.137,
    mass=0.175,
    gravity=9.81,
)

HUMMEL_F2302 = DiscParameters(
    air_density=1.23,
    radius=0.269 / 2,
    mass=0.175,
    gravity=9.794,
)

LORENZ_INSTRUMENTED = DiscParameters(
    air_density=1.1,
    radius=0.275 / 2,
    mass=0.204,
    gravity=9.81,
)
