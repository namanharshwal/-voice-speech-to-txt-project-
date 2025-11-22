from setuptools import setup

package_name = 'speech_recognition_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/chatbot_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='comp-point',
    maintainer_email='comp-point@todo.todo',
    description='Package for speech recognition',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'speech_recognition_node = speech_recognition_pkg.speech_recognition_node:main',
            'nlp_node = speech_recognition_pkg.nlp_node:main',
            'dialogue_management_node = speech_recognition_pkg.dialogue_management_node:main',
            'tts_node = speech_recognition_pkg.tts_node:main'
        ],
    },
)
