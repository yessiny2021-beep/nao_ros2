#!/usr/bin/env python3
import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, TextSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    nao_description_share = get_package_share_directory('nao_description')
    nao_gazebo_share = get_package_share_directory('nao_gazebo')
    ros_gz_sim_share = get_package_share_directory('ros_gz_sim')

    # Get URDF
    urdf_path = os.path.join(nao_description_share, 'urdf', 'nao.urdf')
    with open(urdf_path, 'r') as f:
        robot_description_content = f.read()

    # World selection - must be LaunchConfiguration
    world_name = LaunchConfiguration('world')
    world_file = PathJoinSubstitution([
        FindPackageShare('nao_gazebo'),
        'worlds',
        [world_name, '.sdf']
    ])
    
    gz_args = LaunchConfiguration('gz_args')

    # Launch Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim_share, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args': [gz_args, TextSubstitution(text=' '), world_file]
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'world',
            default_value='empty',
            description='World name (empty, house, pick_and_place_demo)'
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
)
    ])