
# Smart Fuel Station Patrol Drone 🚀⛽

An advanced, autonomous drone patrol system engineered to monitor fuel station environments. This project integrates **PX4 Autopilot**, **Gazebo Harmonic**, and **MAVSDK-Python** to simulate and execute intelligent surveillance and automated inspection missions.

Developed as a capstone application demonstrating the practical implementation of autonomous unmanned systems.

---

## 📌 Project Overview

This repository features a comprehensive simulation of a smart fuel station where an autonomous UAV (Unmanned Aerial Vehicle) performs critical patrol missions around the infrastructure and stationary vehicles. 

The drone follows optimized, predefined 3D flight paths, stops at designated high-priority checkpoints for inspection, monitors environmental safety, and executes a precise Return-to-Home (RTH) and landing sequence. The architecture is highly scalable, serving as a robust foundation for implementing edge-AI computer vision and dynamic obstacle avoidance.

---

## ✨ Key Features

* **🤖 Fully Autonomous Flight Operations:** Automated pre-flight checks, arming, precision takeoff, and safe landing sequences.
* **🛡️ Strategic Inspection Patrols:** Pre-programmed missions focused on fuel pumps, perimeter security, and vehicle inspection checkpoints.
* **🌐 High-Fidelity Simulation:** Built using the cutting-edge **Gazebo Harmonic** environment with custom-designed fuel station worlds and 3D assets.
* **🎮 Robust Offboard Control:** Implements **MAVSDK (Python)** to handle low-level MAVLink communication and navigation commands seamlessly.
* **⚡ Architectural Extensibility:** Designed modularly to easily integrate real-time computer vision models (e.g., YOLO) for hazard and anomaly detection.

---

## 🛠️ Core Technologies & Environment

| Technology / OS | Role in the Project | Official Link |
| :--- | :--- | :--- |
| ![OS - Ubuntu 22.04](https://img.shields.io/badge/OS-Ubuntu%2022.04-red.svg) | The core operating system used for developing, compiling, and running the simulation. | [Ubuntu](https://ubuntu.com/) |
| ![Autopilot - PX4](https://img.shields.io/badge/Autopilot-PX4-blue.svg) | Acts as the brain of the drone, providing the software flight stack and SITL environment. | [PX4 Autopilot](https://px4.io/) |
| ![Simulation - Gazebo Harmonic](https://img.shields.io/badge/Simulation-Gazebo%20Harmonic-orange.svg) | The 3D robotics simulator used to host the physics engine and the custom fuel station environment. | [Gazebo Harmonic](https://gazebosim.org/) |
| ![Control - MAVSDK-Python](https://img.shields.io/badge/Control-MAVSDK--Python-green.svg) | The API and development kit used to write Python scripts for autonomous offboard drone navigation. | [MAVSDK-Python](https://mavlink.io/en/mavsdk/) |

---

## 🏗️ System Architecture

```text
       ┌──────────────────────────────────────┐
       │               PX4 SITL               │
       └──────────────────┬───────────────────┘
                          │ (MAVLink Data)
                          ▼
       ┌──────────────────────────────────────┐
       │      Gazebo Harmonic Simulation      │
       │    ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─     │
       │       Custom Fuel Station World      │
       └──────────────────▲───────────────────┘
                          │ (Control Commands)
                          ▼
       ┌──────────────────────────────────────┐
       │         MAVSDK Python Control        │
       │    ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─     │
       │       Autonomous Patrol Mission      │
       └──────────────────────────────────────┘

```

---

## 📋 Patrol Mission Workflow

The automated mission lifecycle executes the following sequential pipeline:

```text
[Connect] ──► [Arm Drone] ──► [Takeoff] ──► [Navigate Waypoints] ──► [Inspect Area] ──► [RTH] ──► [Land Safely]

```

1. **Establish Connection:** Initialize communication with the PX4 SITL vehicle over UDP.
2. **Arm System:** Verify flight readiness and arm the propulsion system.
3. **Takeoff Sequence:** Ascend autonomously to the target patrol altitude.
4. **Waypoint Navigation:** Execute the flight plan navigating through predefined critical station nodes.
5. **Station Monitoring:** Hover and inspect vehicle bays and fuel-dispensing areas.
6. **Return to Home (RTH):** Compute safe vectors back to the initial launch coordinates.
7. **Precision Landing:** Land safely and disarm the motors.

---

## 📂 Project Structure

```text
Smart-Fuel-Station-Patrol-Drone/
│
├── worlds/
│   └── fuel_station.world       # Custom Gazebo simulation environment
│
├── models/                      # 3D Assets and SDF files
│   ├── fuel_station/            # Fuel station structural models
│   ├── vehicles/                # Static and dynamic vehicle models
│   └── drone_assets/            # Drone-specific physical and sensor profiles
│
├── scripts/
│   └── patrol_mission.py        # Core MAVSDK flight control script
│
├── images/                      # Documentation and README media assets
└── README.md

```

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/Smart-Fuel-Station-Patrol-Drone.git](https://github.com/YOUR_USERNAME/Smart-Fuel-Station-Patrol-Drone.git)
cd Smart-Fuel-Station-Patrol-Drone

```

### 2. Install Dependencies

Ensure your PX4 environment is fully configured, then install the Python SDK:

```bash
pip install mavsdk

```

---

## 🎮 Running the Simulation

### Step 1: Launch PX4 SITL with Gazebo Harmonic

Initialize the simulation world along with the drone model (e.g., `x500` quadcopter):

```bash
make px4_sitl gz_x500

```

*(Note: Ensure your `PX4_GZ_WORLD` variable points to your custom `fuel_station.world` if configured globally).*

### Step 2: Execute the Autonomous Mission

Open a new terminal window and trigger the mission controller:

```bash
python3 scripts/patrol_mission.py

```

---

## 📈 Project Results & Evaluation

The system successfully validates the fusion of simulated environments and modern robotic SDKs. Key achievements include:

* Stable, repeatable autonomous navigation within enclosed/semi-enclosed infrastructure models.
* Zero-latency execution of flight commands via MAVSDK under simulated offboard modes.
* A robust testing sandbox for critical infrastructure security testing without real-world risks.

---

## 🔮 Future Enhancements

* [ ] **AI-Powered Object Detection:** Integration of YOLOv8 for automated license plate recognition and vehicle counting.
* [ ] **Hazard & Event Monitoring:** Real-time computer vision detection for fire, smoke, or safety violations (e.g., phone usage).
* [ ] **Dynamic Obstacle Avoidance:** Implementing VFH or ROS2 Nav2 paths to handle moving vehicles.
* [ ] **Multi-UAV Coordination:** Swarm patrolling for continuous, multi-angle station coverage.
* [ ] **Operator Dashboard:** A web-based GUI displaying live video streams, telemetry data, and immediate hazard alerts.

---

## 📸 Screenshots & Media

*Below are visual highlights of the project execution inside the Gazebo environment:*

| Fuel Station Environment | Drone Patrol Mission |
| --- | --- |
|  |  |

| Gazebo Simulation UI | Vehicle Monitoring Scenario |
| --- | --- |
|  |  |

---

***Developed as part of the Unmanned Systems Technology Bootcamp provided by Tuwaiq Academy.*** 🇸🇦🏆
