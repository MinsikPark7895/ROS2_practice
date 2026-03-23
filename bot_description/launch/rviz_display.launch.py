 
from launch import LaunchDescription
from launch_ros.actions import Node 
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue

# 파일 경로 처리
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    # 패키지 이름
    package_name = 'bot_description'

    
    urdf_file = os.path.join(
        get_package_share_directory(package_name),
        'xacro',
        # 'arm.xacro',
        # 'gripper.xacro',
        'arm_with_gripper.xacro'
    )

    # RViz 설정 파일
    rviz_config_file = os.path.join(
        get_package_share_directory(package_name),
        'config',
        'display.rviz'
    )
 
    robot_description = ParameterValue(
        Command(['xacro ', urdf_file]),
        value_type=str
    )

    return LaunchDescription([
        
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config_file]
        ),

       
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',             
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),

         
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            
        ),     


    ])