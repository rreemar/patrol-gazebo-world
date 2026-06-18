# Smart Fuel Station Patrol Drone 🚀⛽

[![PX4 Autopilot](https://img.shields.io/badge/Autopilot-PX4-blue.svg)](https://px4.io/)
[![Gazebo Harmonic](https://img.shields.io/badge/Simulation-Gazebo%20Harmonic-orange.svg)](https://gazebosim.org/)
[![MAVSDK Python](https://img.shields.io/badge/Control-MAVSDK--Python-green.svg)](https://mavlink.io/en/mavsdk/)
[![Platform](https://img.shields.io/badge/OS-Ubuntu%2022.04-red.svg)](https://ubuntu.com/)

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
