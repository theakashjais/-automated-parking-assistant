# Reverse Park | ADAS simulation

Can a car reverse into a perpendicular bay and stop if something enters its path? This Python simulation checks a planned manoeuvre against the footprint of a 4.5 × 1.8 m car at intervals of at most 5 cm.

![Final vehicle positions and rear axle paths in three scenarios](scenarios.svg)

**Try it offline** — Download the repository, unzip it and open `demo.html` in a browser. Select a scenario and press Play or scrub through the trajectory. The narrow bay is rejected immediately.

| Scenario | Expected behaviour | Simulated travel |
| --- | --- | ---: |
| 2.80 m bay | Park at the target | 11.069 m |
| Obstacle appears during reversal | Stop with 0.25 m rear clearance | 9.419 m |
| 2.20 m bay | Reject before moving | 0 m |

## Reproduce the results

Run from the project directory with Python 3.12. Only the standard library is needed.

```bash
python3 -m unittest -v
python3 build.py
open demo.html
```

The last command is for macOS. The build regenerates the interactive replay and [CSV summary](results.csv). The GitHub Actions workflow checks the tests and generated outputs on push and pull request.

## How it works

1. **Check width.** The 1.8 m body needs 0.25 m on each side, so a bay below 2.30 m is rejected. Passing this check does not guarantee a clear path.
2. **Plan.** Starting at rear axle coordinates (4.5, 4.5) m facing east, reverse along a 4.5 m radius quarter circle. Then reverse 4 m straight south to (0, −4) m facing north.
3. **Propagate.** In [parking.py](parking.py), the kinematic bicycle model uses curvature tan(steering) / wheelbase. A 2.7 m wheelbase gives about −31° steering. Negative reverse travel times negative curvature increases heading. Each constant-curvature segment is integrated analytically.
4. **Check before moving.** Project the buffered car and each obstacle onto both rectangles’ axes. A gap on any axis means separation. Otherwise reject the proposed step. The orange block appears when rear axle y reaches −1 m.
5. **Validate.** The goal requires less than 5 cm error on each axis and less than 0.01 rad heading error. [Eight tests](test_parking.py) also check steering direction, body rotation, clearance and rejection.

## Scope

This is an educational, open-loop simulation with a fixed starting pose, perfect geometry, instantaneous stopping and no tyre slip. The browser replays Python outputs. There is no sensor perception, feedback tracking, braking model or continuous collision guarantee. Never use it to control a vehicle.

A useful next experiment is to perturb the initial heading by 3° and measure the final lateral error before adding feedback control.

See [Study guide](STUDY.md) for experiments and interview questions. The initial implementation was generated with AI assistance.
