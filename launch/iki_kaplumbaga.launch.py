from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='2.0',
        description='kt1 kaplumbagasinin dogrusal hizi'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='4.0',
        description='kt2 kaplumbagasinin dogrusal hizi'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    turtlesim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim'
    )

    turtlesim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim'
    )

    daire_kt1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_kontrol',
        parameters=[{'hiz': hiz1}]
    )

    daire_kt2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_kontrol',
        parameters=[{'hiz': hiz2}]
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        turtlesim_kt1,
        turtlesim_kt2,
        daire_kt1,
        daire_kt2
    ])
