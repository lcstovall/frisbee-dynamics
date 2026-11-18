# Hummel f2302 validation reference

`hummel_f2302_digitized_positions.csv` is a coarse, graph-digitized reference for the position trajectory shown as Figure 3-6 (“Experimental translational states”) in Sarah Hummel’s 2003 thesis, *Frisbee Flight Simulation and Throw Biomechanics*.

## Provenance and limits

- Flight: f2302, a 175 g Discraft UltraStar / standard-size Ultimate disc.
- Figure time span: 0–1.5 s; plotted position span reaches approximately 15 m in x.
- Values were read from the printed axes and curves at 0.1 s increments. They are approximate graph digitizations, rounded to 0.1 m (except the t=0 coordinates copied from the release-condition table); they are not the original camera samples. Treat all graph-digitized components as approximate, with roughly 0.1–0.2 m uncertainty and greater uncertainty where y and z traces overlap.
- Hummel reports 200 Hz camera capture for long flights, but only the beginning and ending 2–3 m were captured. The full-flight state curve is a processed estimate in the thesis, not a continuous raw 3D measurement. It is useful for a first-pass trajectory comparison, not independent high-accuracy validation.
- The thesis coordinates and Euler conventions must be transformed to the notebook’s conventions before comparing. The table’s initial positions are retained as its stated origin; do not reset them to zero unless both trajectories are shifted consistently.
- Shotshaper is a simulator focused on disc-golf discs. Its repository's throw records are not UltraStar ground truth, so this reference set uses Hummel instead.

## Release conditions (Table 3-3)

| Quantity | Value |
|---|---:|
| Mass | 0.175 kg |
| Diameter | 0.269 m |
| Initial position `(x, y, z)` | `(-0.90, -0.63, -0.91) m` |
| Initial translational velocity `(vx, vy, vz)` | `(13.42, -0.41, 0.001) m/s` |
| Initial Euler angles `(phi, theta, gamma)` | `(-0.07, 0.21, 5.03) rad` |
| Initial Euler rates `(phi_dot, theta_dot, gamma_dot)` | `(-14.94, -1.48, 54.25) rad/s` |
| Spin rate | `54.25 rad/s` = `517.9 rpm` |

The thesis lists `rho = 1.23 kg/m^3`, `g = 9.794 m/s^2`, `Izz = 0.00235 kg m^2`, and `Ixx = Iyy = 0.00122 kg m^2` for the model parameters.

## Source

- Hummel thesis PDF: https://morleyfielddgc.wordpress.com/wp-content/uploads/2009/04/hummelthesis.pdf (Figure 3-6 and Table 3-3, printed pp. 43–44)
- UC Davis research page: https://research.engineering.ucdavis.edu/biosport/sample-page/test-page-1/frisbee-flight-simulation-and-throw-biomechanics/
- Shotshaper reference implementation: https://github.com/kegiljarhus/shotshaper


## Lorenz instrumented-flight benchmark

`lorenz_instrumented_flight_summary.csv` records the published summary measurements for Lorenz's near-level Wham-O Competition Frisbee flight: approximately 24 m to impact in 2.4 s, an initial speed estimated at about 17 m/s, spin decreasing from about 6.5 to 5.5 rev/s, and a total instrumented mass reported as 0.204 kg. This is a summary benchmark, not raw time-series or xyz trajectory data. The paper plots radial and axial accelerometer traces but does not provide a downloadable raw CSV. The notebook compares the model's range and flight time against the reported endpoint, using 0.204 kg for this run.

Caveats: launch height and exact release attitude are not reported for this throw; the speed and angle of attack are estimates; wind affected the measured flight; and the notebook's current model holds spin constant and uses its existing aerodynamic coefficients. Lorenz reports 0.204 kg for the loaded disc in the equipment description, then uses 0.215 kg in a later force calculation; this notebook follows the requested 0.204 kg.

Source: R. D. Lorenz, [*Flight and attitude dynamics measurements of an instrumented Frisbee*](https://doi.org/10.1088/0957-0233/16/3/017), Measurement Science and Technology 16 (2005), 738–748. The detailed text and figures are also available in the [author's manuscript](https://citeseerx.ist.psu.edu/document?doi=6df91862e4578151f794df9a425043e4a923592e&repid=rep1&type=pdf).
