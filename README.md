# nao_ros2

![ROS 2](https://img.shields.io/badge/ROS-2-blue)
![License](https://img.shields.io/badge/license-Apache--2.0-green)

## Overview
This repository contains ROS 2 packages for the NAO humanoid robot, including simulation, visualization, motion planning, and control capabilities.

![NAO Robot in RViz](docs/images/nao_rviz.png)

## Packages

### Core Packages
- **nao_meshes** - 3D mesh files for NAO robot visualization
- **nao_description** - URDF robot description and visualization tools
- **nao_button_sim** - Interactive button simulator for NAO robot

### Simulation & Control
- **nao_bringup** - Launch files and configurations for bringing up NAO systems
- **nao_gazebo** - Gazebo simulation environment for NAO robot
- **nao_control** - ROS 2 Control integration and controller configurations

### Motion Planning
- **nao_moveit_config** - MoveIt 2 configuration for NAO motion planning

### Development Tools
- **nao_interfaces** - Custom ROS 2 messages, services, and actions
- **nao_demos** - Example demonstrations and applications
- **nao_system_tests** - Integration and system-level tests

## Installation

### Prerequisites
- ROS 2 Jazzy or later
- Ubuntu 24.04 or later
- Colcon build tool

### Build Instructions
```bash
# Create workspace
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src

# Clone repository
git clone https://github.com/yourusername/nao_ros2.git

# Install dependencies
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y

# Build
colcon build

# Source workspace
source install/setup.bash
```

## Quick Start

### Visualize NAO in RViz
```bash
ros2 launch nao_description display.launch.py
```

### Run NAO Button Simulator
```bash
ros2 launch nao_button_sim rviz_launch.py
```

This launches an interactive button simulator with RViz visualization. Use keyboard keys to simulate button presses:
- **G** - Chest button
- **C** - Left Foot Bumper Left
- **V** - Left Foot Bumper Right
- **B** - Right Foot Bumper Left
- **N** - Right Foot Bumper Righ

The simulator publishes button states to `/sensors/buttons` topic at 50Hz.

### Launch Gazebo Simulation

**⚠️ GPU Driver Note**: Due to a Mesa 25.x driver bug with Qt5/EGL integration on Intel Raptor Lake, Gazebo GUI mode causes segmentation faults. **Solution: Use headless mode + RViz visualization** (recommended).

#### Option 1: Headless Gazebo + RViz (RECOMMENDED)
```bash
# Terminal 1: Launch Gazebo in headless mode (physics simulation)
ros2 launch nao_gazebo gazebo.launch.py

# Terminal 2: In another terminal, launch RViz for visualization
ros2 launch nao_description display.launch.py
```
Option 3: Enable Gazebo GUI (Will Likely Crash)
ros2 launch nao_gazebo gazebo.launch.py gz_args:='--physics-engine gz-physics-bullet-featherstone-plugin'

#### Option 2: Different World Environments (also headless)
```bash
ros2 launch nao_gazebo nao_world.launch.py world:=house
ros2 launch nao_gazebo nao_world.launch.py world:=pick_and_place_demo
```

**Features**:
- ✅ 39 DAE mesh files (10.62 MB) - all valid and fully functional
- ✅ Physics simulation with collision detection fully functional
- ✅ Robot state publisher for RViz visualization
- ✅ Support for multiple world environments (empty, house, pick_and_place_demo)
- ✅ Complete NAO V40 kinematic model with accurate joint limits
- ✅ Automatic mesh file path resolution for Gazebo compatibility
- ✅ Entity spawning verified and working
- ✅ Stable headless mode (no GUI crashes)

### Start MoveIt Planning
```bash
ros2 launch nao_moveit_config move_group.launch.py
```

## Package Structure
```
nao_ros2/
├── nao_meshes/              # 3D mesh files
├── nao_description/         # URDF & visualization
├── nao_button_sim/          # Interactive simulator
├── nao_bringup/            # System launch files
├── nao_gazebo/             # Gazebo simulation
├── nao_control/            # Controllers
├── nao_moveit_config/      # MoveIt configuration
├── nao_interfaces/         # Custom messages/services
├── nao_demos/              # Demo applications
└── nao_system_tests/       # Integration tests
```

## Features
- ✅ Full URDF model with accurate kinematics
- ✅ RViz visualization with joint state control
- ✅ Gazebo simulation support
- ✅ MoveIt 2 integration for motion planning
- ✅ ROS 2 Control framework integration
- ✅ Custom interfaces for NAO-specific functionality
- ✅ Comprehensive test suite

## Contributing
Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) before submitting pull requests.

## License
This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Maintainers
- Yessin yessiny2021@gmail.com

## Acknowledgments
- Based on the NAO robot by SoftBank Robotics


## Related Projects
- [nao_robot](https://github.com/ros-naoqi/nao_robot) - Original ROS 1 packages
- [mycobot_ros2](https://github.com/automaticaddison/mycobot_ros2) - Similar project structure

## Support
For issues and questions:
- GitHub Issues: [Create an issue](https://github.com/yourusername/nao_ros2/issues)
- ROS Answers: Tag your questions with `nao` and `ros2`
