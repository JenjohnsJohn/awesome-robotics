# awesome-robotics

**Developer preview · MIT**

## Purpose

Plan a collision-free route through a small occupancy grid. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [ROS 2 Navigation concepts](https://docs.nav2.org/concepts/index.html)
- [ROS 2 coordinate frames](https://docs.ros.org/en/rolling/Concepts/Intermediate/About-Tf2.html)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This grid search is an offline teaching model. It does not control motors, fuse sensors, model dynamics, guarantee real-world clearance or certify robot safety.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

