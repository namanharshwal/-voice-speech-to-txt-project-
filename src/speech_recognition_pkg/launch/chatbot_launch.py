from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='speech_recognition_pkg',
            executable='speech_recognition_node',
            name='speech_recognition_node'
        ),
        Node(
            package='speech_recognition_pkg',
            executable='nlp_node',
            name='nlp_node'
        ),
        Node(
            package='speech_recognition_pkg',
            executable='dialogue_management_node',
            name='dialogue_management_node'
        ),
        Node(
            package='speech_recognition_pkg',
            executable='tts_node',
            name='tts_node'
        ),
    ])
