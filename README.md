# Frisbee Flight Dynamics

A physics-based simulation of frisbee flight trajectories using aerodynamic principles and Euler angle rotations.

## Overview

This project models the 3D flight dynamics of a frisbee disc under the influence of:
- **Aerodynamic forces**: lift and drag as functions of angle of attack
- **Gravity**: constant gravitational acceleration
- **Spin-induced precession**: gyroscopic effects from disc rotation

The simulation uses a coupled system of ODEs for translational motion (position and velocity) and rotational motion (Euler angles and angular rates).

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/lcstovall/frisbee-dynamics.git
   cd frisbee-dynamics
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the analysis (from repository root):
   ```bash
   jupyter notebook notebooks/frisbee_dynamics.ipynb
   ```

## Running the Notebook

**Always run from the repository root directory:**
```bash
cd /Users/lukestovall/Code/frisbee-dynamics
jupyter notebook notebooks/frisbee_dynamics.ipynb
```

The notebook:
- Simulates frisbee flight under various conditions
- Compares results against published experimental references (Hummel, Lorenz)
- Generates trajectory plots and analysis figures
- Demonstrates spin symmetry in opposite rotation directions

### Troubleshooting

If you get `ModuleNotFoundError: No module named 'src'`:
- Make sure you're running the notebook from the repository root
- The first cell of the notebook sets the working directory, but verify it worked by checking:
  ```python
  import os
  print(os.getcwd())  # Should show: /Users/lukestovall/Code/frisbee-dynamics
  ```

## Repository Structure

```
frisbee-dynamics/
├── src/                    # Python simulation modules
│   ├── aerodynamics.py     # Lift, drag, and moment coefficients
│   ├── physics.py          # Physical constants and disc parameters
│   └── dynamics.py         # ODE formulation and solver integration
├── data/                   # Reference validation datasets
│   ├── README.md           # Data source documentation
│   ├── hummel_f2302_digitized_positions.csv
│   └── lorenz_instrumented_flight_summary.csv
├── notebooks/              # Jupyter notebooks
│   └── frisbee_dynamics.ipynb
├── figs/                   # Generated plots (PDF, 600 DPI)
├── venv/                   # Python virtual environment
├── requirements.txt        # Dependencies
└── README.md               # This file
```

## Modules

### `src/aerodynamics.py`
Aerodynamic coefficient functions:
- `lift_coeff(alpha)` - Lift coefficient as a function of angle of attack
- `drag_coefficient(alpha)` - Drag coefficient function
- `moment_coeff(alpha)` - Moment coefficient function

### `src/physics.py`
Physical parameters and disc specifications:
- `DiscParameters` class - Encapsulates physical constants and inertia calculations
- `STANDARD_DISC` - Default frisbee parameters
- `HUMMEL_F2302` - Parameters for Hummel validation reference
- `LORENZ_INSTRUMENTED` - Parameters for Lorenz validation reference

### `src/dynamics.py`
Core ODE system for flight simulation:
- `disc_normal(phi, theta, psi)` - Compute disc normal vector in Earth coordinates
- `angle_terms(...)` - Flow and aerodynamic angle calculations
- `velocity_derivatives(...)` - Translational accelerations
- `orientation_derivatives(...)` - Angular velocity from gyroscopic precession
- `frisbee_feedback_ode(...)` - Main ODE function for `scipy.integrate.solve_ivp`

## Physics Model

### Coordinate System
- **X**: Forward direction (direction of initial throw)
- **Y**: Leftward direction
- **Z**: Upward direction (vertical)

### Orientation
Disc orientation described by three Euler angles:
- **φ (Roll)**: Rotation about the forward (X) axis
- **θ (Pitch)**: Rotation about the lateral (Y) axis  
- **ψ (Yaw)**: Rotation about the vertical (Z) axis

### Aerodynamic Model
- **Lift coefficient**: `Cl(α) = 0.3331 + 1.9124·α`
- **Drag coefficient**: `Cd(α) = 0.1769 + 0.685·(α - α₀)²`
- **Moment coefficient**: `Cm(α) = -0.0821 + 0.4338·α`

Where α is the angle of attack.

### Forces
- **Translational motion**: Governed by aerodynamic lift and drag, plus gravity
- **Rotational motion**: Driven by gyroscopic precession from aerodynamic moment

For complete equations and derivations, see the accompanying paper or comments in `src/dynamics.py`.

## Validation References

The project validates against two published experimental studies:

### Hummel f2302 (2003)
Graph-digitized trajectory data from Sarah Hummel's thesis *Frisbee Flight Simulation and Throw Biomechanics*. Provides a 1.5-second reference trajectory for a standard 175 g Ultimate disc. See [data/README.md](data/README.md) for details.

### Lorenz Instrumented Flight (2005)
Flight range and duration measurements from R. D. Lorenz's instrumented Wham-O Competition disc study. Demonstrates the model's capability to match end-state predictions for different disc mass and spin configurations. See [data/README.md](data/README.md) for details.

## Key References

- Hummel, S. A. (2003). *Frisbee Flight Simulation and Throw Biomechanics*. PhD thesis, UC Davis.
- Lorenz, R. D. (2005). Flight and attitude dynamics measurements of an instrumented Frisbee. *Measurement Science and Technology* 16, 738–748. https://doi.org/10.1088/0957-0233/16/3/017

## License

See [LICENSE](LICENSE) for details.
