#!/usr/bin/env python3
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = FindPackageShare('nao_description').find('nao_description')
    urdf_path = os.path.join(pkg_share, 'urdf', 'nao.urdf')

    with open(urdf_path, 'r') as f:
        robot_description_content = f.read()

    # Get path to RViz2 wrapper script from nao_button_sim package
    try:
        button_sim_share = get_package_share_directory('nao_button_sim')
        rviz2_wrapper = os.path.join(button_sim_share, 'scripts', 'rviz2_wrapper.sh')
        joint_state_gui_wrapper = os.path.join(button_sim_share, 'scripts', 'joint_state_publisher_gui_wrapper.sh')
    except:
        # Fallback to direct commands if wrappers not available
        rviz2_wrapper = 'rviz2'
        joint_state_gui_wrapper = 'joint_state_publisher_gui'

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description_content}]
        ),

        # GUI pour tester les joints - using wrapper to avoid snap conflicts
        ExecuteProcess(
            cmd=[joint_state_gui_wrapper, '--ros-args', '-r', '__node:=joint_state_publisher_gui'],
            output='screen',
            shell=False
        ),

        # Lancer RViz2 with wrapper to avoid snap conflicts
        ExecuteProcess(
            cmd=[rviz2_wrapper, '-d', os.path.join(pkg_share, 'rviz', 'nao_display.rviz')],
            output='screen',
            shell=False
        )
    ])

