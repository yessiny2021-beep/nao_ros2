import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    moveit_config = (
        MoveItConfigsBuilder("nao")
        .robot_description(
            file_path=os.path.join(
                get_package_share_directory("nao_description"),
                "urdf",
                "nao.urdf",
            )
        )
        .robot_description_semantic(
            file_path=os.path.join(
                get_package_share_directory("nao_moveit_config"),
                "config",
                "nao.srdf",
            )
        )
        .trajectory_execution(
            file_path=os.path.join(
                get_package_share_directory("nao_moveit_config"),
                "config",
                "trajectory_execution.xml",
            )
        )
        .planning_pipelines(
            pipelines=["ompl"],
            default_pipeline="ompl",
        )
        .to_moveit_configs()
    )

    move_group_node = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[moveit_config.to_dict()],
    )

    rviz_config_file = os.path.join(
        get_package_share_directory("nao_moveit_config"),
        "config",
        "moveit.rviz",
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="log",
        arguments=["-d", rviz_config_file],
        parameters=[
            moveit_config.robot_description,
            moveit_config.robot_description_semantic,
        ],
    )

    static_tf_node = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        name="static_transform_publisher",
        output="log",
        arguments=["0", "0", "0", "0", "0", "0", "world", "base_footprint"],
    )

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        name="robot_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description],
    )

    return LaunchDescription(
        [
            static_tf_node,
            robot_state_publisher_node,
            move_group_node,
            rviz_node,
        ]
    )