#!/usr/bin/env python3
import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, TextSubstitution
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

from launch.actions import RegisterEventHandler, TimerAction
from launch.event_handlers import OnProcessExit


def generate_launch_description():
    nao_gazebo_share = get_package_share_directory('nao_gazebo')
    nao_description_share = get_package_share_directory('nao_description')
    ros_gz_sim_share = get_package_share_directory('ros_gz_sim')

    urdf_path = os.path.join(nao_description_share, 'urdf', 'nao.urdf')
    with open(urdf_path, 'r') as f:
        robot_description_content = f.read()

    world_default = os.path.join(nao_gazebo_share, 'worlds', 'empty.sdf')
    world = LaunchConfiguration('world')
    gz_args = LaunchConfiguration('gz_args')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args': [gz_args, TextSubstitution(text=' '), world]
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'world',
            default_value=world_default,
            description='Path to Gazebo world file.'
        ),
        DeclareLaunchArgument(
            'gz_args',
            default_value='-r -s --headless-rendering --physics-engine gz-physics-bullet-featherstone-plugin',
            description='Arguments passed to Gazebo Sim.'
        ),
        gazebo,
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[
                {'robot_description': robot_description_content},
                {'use_sim_time': True}
            ]
        ),
        Node(
    package='ros_gz_sim',
    executable='create',
    arguments=[
        '-name', 'nao',
        '-file', urdf_path,
        '-z', '0.33'  # Spawn 33cm above ground (NAO's approximate standing height)
    ],
    output='screen'
),
        # Load controller manager configuration
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            parameters=[
                {'robot_description': robot_description_content},
                os.path.join(nao_gazebo_share, 'config', 'ros_controllers.yaml'),
                {'use_sim_time': True}
            ],
            output='screen'
        ),
        
        # Spawn joint state broadcaster
        Node(
            package='controller_manager',
            executable='spawner',
            arguments=['joint_state_broadcaster'],
            output='screen'
        ),
        
        # Spawn controllers with delay
        TimerAction(
            period=2.0,
            actions=[
                Node(
                    package='controller_manager',
                    executable='spawner',
                    arguments=['head_controller'],
                    output='screen'
                ),
            ]
        ),
        TimerAction(
            period=2.5,
            actions=[
                Node(
                    package='controller_manager',
                    executable='spawner',
                    arguments=['left_arm_controller'],
                    output='screen'
                ),
            ]
        ),
        TimerAction(
            period=3.0,
            actions=[
                Node(
                    package='controller_manager',
                    executable='spawner',
                    arguments=['right_arm_controller'],
                    output='screen'
                ),
            ]
        ),
        TimerAction(
            period=3.5,
            actions=[
                Node(
                    package='controller_manager',
                    executable='spawner',
                    arguments=['left_leg_controller'],
                    output='screen'
                ),
            ]
        ),
        TimerAction(
            period=4.0,
            actions=[
                Node(
                    package='controller_manager',
                    executable='spawner',
                    arguments=['right_leg_controller'],
                    output='screen'
                ),
            ]
        ),
    ])