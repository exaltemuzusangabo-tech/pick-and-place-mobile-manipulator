# Design and Simulation of a Pick-and-Place Mobile Manipulator

Robotics II (MAR3106) capstone project, Faculty of Engineering, Department of Mechatronics and Robotics Engineering,
International University of East Africa (IUEA).

- **Group 1:** Muzusangabo Toto (24/511/BSMRE-J), Ashuza Cirhuza (24/637/BSMRE-J)
- **Supervisor:** Dr. Stanley Mugisha
- **Submission date:** 29 November 2026

## 1. What this project does

A four-wheeled mobile base carries a 3-DOF arm (waist, shoulder, elbow) and a two-jaw gripper.
In simulation the robot drives straight to a 40 mm cube, grasps it, drives straight again,
puts the cube down on the floor and retracts its arm. The run lasts 21 s.

Every command is a function of the simulation time `t`:

| Function | Role |
|:--|:--|
| `driving(t)` | Base: cubic position / parabolic velocity profiles, returns the four wheel speeds |
| `arm_ik(t, ...)` | Arm: closed-form inverse kinematics and cubic / quintic joint trajectories, returns the joint and jaw angles |

## 2. Repository structure


```
.
├── README.md
├── cad/
│   ├── robotics2_project.SLDASM           Final robot's assembly
│   ├── Gripper Assem 1.SLDASM.SLDASM      Prototype of gripper assembly
│   ├── gripperaassemblyreal.SLDASM        Gripper assembly
│   ├── [part files].SLDPRT                SolidWorks parts
│   ├── Base.SLDPRT                        Chassis
│   ├── base_arm.SLDPRT
│   ├── BaseChassis.SLDPRT
│   ├── Gear Arm 1.SLDPRT
│   ├── Gear Arm 2.SLDPRT
│   ├── Grip.SLDPRT
│   ├── link1.SLDPRT
│   ├── link2.SLDPRT
│   ├── link.SLDPRT
│   ├── linkgripper.SLDPRT
│   ├── Microservo horn.SLDPRT
│   ├── plates.SLDPRT
│   ├── Servo Micro.SLDPRT
│   ├── wheel.SLDPRT
├── simulink/
│   ├── robotics2_project.slx                Simulink / Simscape Multibody model
│   ├── robotics2_project.slxc
│   ├── driving.m                       Base controller (MATLAB Function block)
│   └── arm_ik.m                        Arm controller (MATLAB Function block)
├── kinematics/
│   └── Forwar_mobile_manipulator.py     Forward-kinematics check for 3 joint configurations
├── results/
│   ├── Simulation result.mp4          Screen recording of the Mechanics Explorer replay
├── docs/
│   └── Mobile_Manipulator_Final_Report.pdf
└── LICENSE
```

## 3. Requirements

| Item | Version |
|:--|:--|
| MATLAB | [R2023a], the version used for the simulation |
| Simulink | same release as MATLAB |
| Simscape | same release as MATLAB |
| Simscape Multibody | same release as MATLAB |
| Python 3 with NumPy | only for `kinematics/fk_check.py` |
| SolidWorks and the Simscape Multibody Link plugin | only to modify the CAD model |

SolidWorks is **not** needed to run the simulation. The CAD model is already imported into the Simulink model.

## 4. How to run the simulation (clean machine)

1. Install MATLAB with Simulink, Simscape and Simscape Multibody.
2. Clone or download this repository:
   ```
   git clone [[[repository link]](https://github.com/exaltemuzusangabo-tech/pick-and-place-mobile-manipulator/edit/main/README.md)](https://github.com/exaltemuzusangabo-tech/pick-and-place-mobile-manipulator/blob/main/README.md)
   ```
3. Start MATLAB and set the current folder to `simulink/`:
   ```matlab
   cd simulink
   ```
4. Open the model:
   ```matlab
   open_system('[model_name].slx')
   ```
5. Check the solver settings (Modeling > Model Settings): variable-step solver `ode15s`, relative tolerance `1e-3`,
   stop time `21` s.
6. Click **Run**. The Mechanics Explorer window opens and shows the robot.
7. Expected result:
   - 0 to 4 s: the robot drives 0.95 m straight to the cube.
   - 4.5 to 10 s: the arm reaches down, the jaws close on the cube, the arm lifts it.
   - 11 to 15 s: the robot drives 0.95 m straight.
   - 15 to 21 s: the arm lowers the cube to the floor, the jaws open, the arm retracts.

If the Mechanics Explorer window does not open, make sure the model has the Mechanics Explorer visualisation enabled
(Simscape > Mechanics Explorer).

## 5. Key parameters

| Parameter | Value |
|:--|:--|
| Wheel diameter | 85.09 mm |
| Wheelbase | 177.60 mm |
| Track width | 220 mm |
| Deck to shoulder, L0 | 44.00 mm |
| Upper arm, L1 | 96.00 mm |
| Forearm + gripper, Leff = L2 + L3 | 80.00 + 89.65 = 169.65 mm |
| Cube | 40 x 40 x 40 mm |
| Floor | 3 x 3 m |
| Contact model | Spatial Contact Force, static / dynamic friction 0.8 / 0.7 |

## 6. Forward-kinematics check

`kinematics/fk_check.py` multiplies the three Denavit-Hartenberg matrices for three joint configurations and prints the
tip position. It is compared with the hand calculation in Section 7 of the report.

```
python kinematics/fk_check.py
```

## 7. Results

The results of the trials, the plots and the comparison with the requirements are in Section 9 of the report
(`docs/Group1_[ShortTitle]_FinalReport.pdf`).

## 8. Known limitations

- The base is open-loop and drives straight only; turning is not implemented.
- The drive distances and the cube position are fixed in `driving.m` and `arm_ik.m`.
- Joints are ideal motion sources: no torque, speed or backlash limits are modelled.
- Results are from simulation only; there is no hardware validation.

## 9. AI-tool declaration

An AI assistant (Claude, by Anthropic) was used to help draft the report text, structure the report, produce figures and
check calculations. The authors reviewed the content and are responsible for every statement and number. See Appendix E
of the report.

## 10. Authors and contact

Group 1, Robotics II (MAR3106), IUEA. [Add your emails if you wish.]
