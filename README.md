# UAV Autonomous Navigation Lab / 无人机自主导航工程

An engineering study project for PX4, ROS, LiDAR-inertial odometry and local planning.

**Current milestone:** offline trajectory analysis and reproducible synthetic experiment. It does not command a real drone.

```bash
python analyze.py samples/synthetic.csv
python -m unittest -v
```

## Architecture (target, not yet integrated)

```mermaid
flowchart LR
  LiDAR[LiDAR + IMU] --> Est[State estimation]
  Est --> Map[Local map]
  Map --> Planner[Local planner]
  Est --> Planner
  Planner --> SITL[PX4 SITL]
  Est --> Logger[Trajectory logs]
  SITL --> Logger
  Logger --> Eval[Offline analysis]
```

## Implemented

- CSV trajectory parser with validation.
- Position RMSE, maximum error, and traveled distance (meters).
- Synthetic sample and deterministic unit tests.

## Roadmap / 路线

1. Run estimator and planner separately on recorded data.
2. Define frame conventions, timestamp alignment, and interface contracts.
3. Validate in SITL with failsafe handling before considering controlled hardware tests.
4. Document the actual Livox Mid-360, RK3588 and PX4 integration when available.

Existing open-source projects will be credited and their licenses respected. This is an AI-assisted starter, not a verified autonomous flight system. Never interpret synthetic experiment results as real flight results.
