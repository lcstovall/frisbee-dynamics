"""Aerodynamic coefficient functions for frisbee flight."""

import numpy as np


def lift_coeff(alpha):
    """Return the lift coefficient as a function of angle of attack (alpha)."""
    return 0.3331 + 1.9124 * alpha


def drag_coefficient(alpha):
    """Return the drag coefficient as a function of angle of attack (alpha)."""
    alpha_zero_lift = -0.3331 / 1.9124
    return 0.1769 + 0.685 * (alpha - alpha_zero_lift)**2


def moment_coeff(alpha):
    """Return the moment coefficient as a function of angle of attack (alpha)."""
    return -0.0821 + 0.4338 * alpha
