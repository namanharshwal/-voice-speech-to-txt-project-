This is a ROS2-based Speech-to-Text and Text-to-Speech system with two main packages:

parler_tts_ros - Text-to-Speech using Parler TTS models

speech_recognition_pkg - Speech recognition with dialogue management

📋 COMMAND SEQUENCE FOR SETUP AND EXECUTION
Prerequisites
OS: Ubuntu 22.04 (Jammy Jellyfish)

ROS2: Humble Hawksbill

Python: 3.10

Step-by-Step Setup Commands
bash
# 1. Create ROS2 workspace (if not exists)
mkdir -p ~/colcon_ws/src
cd ~/colcon_ws/src

# 2. Clone the repository
git clone https://github.com/namanharshwal/-voice-speech-to-txt-project-.git
cd -voice-speech-to-txt-project-

# 3. Install parler_tts_ros dependencies
cd ~/colcon_ws/src/-voice-speech-to-txt-project-/src/parler_tts_ros
bash install.sh
# Note: This will take time as it downloads ML models

# 4. Install speech_recognition_pkg dependencies
pip3 install SpeechRecognition
pip3 install pyaudio
pip3 install pyttsx3
pip3 install spacy
python3 -m spacy download en_core_web_sm

# 5. Build the workspace
cd ~/colcon_ws
colcon build --symlink-install

# 6. Source the workspace
source ~/colcon_ws/install/setup.bash

# 7. Download Parler TTS language models (CRITICAL - takes time!)
ros2 run parler_tts_ros model_download
Execution Commands
Terminal 1 - Start Text-to-Speech Server:

bash
source ~/colcon_ws/install/setup.bash
ros2 launch parler_tts_ros parler_tts_server.launch.py
# Wait for "Ready to ParlerTTS in" message before proceeding
Terminal 2 - Start Speech Recognition System:

bash
source ~/colcon_ws/install/setup.bash
ros2 launch speech_recognition_pkg chatbot_launch.py
Terminal 3 - Test Speech Recognition Node Individually:

bash
source ~/colcon_ws/install/setup.bash
ros2 run speech_recognition_pkg speech_recognition_node
Terminal 4 - Monitor recognized text:

bash
source ~/colcon_ws/install/setup.bash
ros2 topic echo /recognized_text
📁 COMPLETE FILE STRUCTURE WITH CODE ANALYSIS
Package 1: parler_tts_ros
install.sh (31 lines)
bash
#!/bin/bash
echo "╔══╣ Install: Parler_tts_ros (STARTING) ╠══╗"

# System dependencies
sudo apt update -y
sudo apt install -y ros-humble-vision-msgs

# Python dependencies
pip3 install numpy==1.23.5
pip3 install soundfile
pip3 install pygame
pip3 install git+https://github.com/getuka/RubyInserter.git

# Clone sobits_msgs dependency
cd ~/colcon_ws/src/
git clone -b humble-devel https://github.com/TeamSOBITS/sobits_msgs.git

# Install Parler TTS and PyTorch
pip3 install parler_tts==0.2.3
pip3 uninstall -y torch torchvision torchaudio
pip3 install torch torchvision torchaudio
pip3 install transformers==4.46.1

echo "╚══╣ Install: Parler_tts_ros (FINISHED) ╠══╝"
package.xml
Package name: parler_tts_ros

Build type: ament_python

Test dependencies: ament_copyright, ament_flake8, ament_pep257, python3-pytest

parler_tts_server.py (360 lines - Main TTS Server)
Key Features:

ROS2 Action Server for Text-to-Speech

Supports multiple language models (English/Japanese)

Uses Parler TTS for high-quality voice synthesis

Real-time audio playback using pygame mixer

GPU/CPU device selection with torch

Configurable speaker voice and speech characteristics

Main Components:

ParlerTTSActionServer class with action server implementation

Audio generation using ParlerTTSForConditionalGeneration

Model compilation with torch.compile for optimization

Japanese text processing with ruby insertion

Feedback mechanism for playback progress

model_download.py
Downloads Parler TTS pre-trained models from HuggingFace

parler_tts_client.py
Action client for testing TTS server

launch/parler_tts_server.launch.py
Launch file to start the TTS action server with parameters

Package 2: speech_recognition_pkg
speech_recognition_node.py (35 lines)
python
import rclpy
from rclpy.node import Node
import speech_recognition as sr
from std_msgs.msg import String

class SpeechRecognitionNode(Node):
    def __init__(self):
        super().__init__('speech_recognition_node')
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.publisher = self.create_publisher(String, 'recognized_text', 10)
        self.timer = self.create_timer(1.0, self.listen_and_recognize)
    
    def listen_and_recognize(self):
        try:
            with self.microphone as source:
                self.get_logger().info('Listening...')
                audio = self.recognizer.listen(source, timeout=5.0)
                text = self.recognizer.recognize_google(audio)
                msg = String()
                msg.data = text
                self.publisher.publish(msg)
                self.get_logger().info(f'Recognized: {text}')
        except Exception as e:
            self.get_logger().error(f'Speech recognition error: {str(e)}')
Key Features:

Uses Google Speech Recognition API

Publishes recognized text to /recognized_text topic

5-second timeout for listening

Continuous listening loop (1 Hz)

nlp_node.py
Natural Language Processing node for intent recognition and entity extraction

dialogue_management_node.py
Manages conversation flow and dialogue state

tts_node.py
Text-to-Speech output node (likely interfaces with parler_tts_ros)

package.xml
Package name: speech_recognition_pkg

Build type: ament_python

Entry points: 4 executable nodes

setup.py
Defines 4 entry points:

speech_recognition_node

nlp_node

dialogue_management_node

tts_node

launch/chatbot_launch.py
Launches all speech recognition pipeline nodes together

🔧 DEPENDENCIES SUMMARY
System Dependencies
ROS2 Humble

ros-humble-vision-msgs

Python 3.10

PyAudio (for microphone input)

PortAudio (system library for PyAudio)

Python Dependencies
text
# Core TTS dependencies
parler_tts==0.2.3
torch, torchvision, torchaudio
transformers==4.46.1
numpy==1.23.5
soundfile
pygame

# Speech Recognition dependencies
SpeechRecognition
pyaudio
pyttsx3

# NLP dependencies
spacy
en_core_web_sm (spaCy model)

# Japanese text processing
rubyinserter
ROS2 Dependencies
sobits_msgs (custom messages from TeamSOBITS)

sobits_interfaces (for TextToSpeech action)

std_msgs

🎯 USAGE NOTES
Parler TTS Model Selection
Available models:

English Mini (default): parler-tts/parler-tts-mini-v1

English Mini Jenny: parler-tts/parler-mini-v1-jenny

Emotional: parler-tts/parler-tts-mini-expresso

CPU-optimized: parler-tts/parler-tiny-v1-jenny

Japanese Mini: 2121-8/japanese-parler-tts-mini

Voice Configuration
Edit parler_tts_server.launch.py to customize:

Speaker gender (male/female or specific name)

Speech speed, pitch, expressiveness

Audio quality parameters

Text Input Guidelines
End sentences with period (.) or Japanese period (。)

Use words instead of numbers (e.g., "one" instead of "1")

Single-word generation takes longer

** 🌐 SYSTEM ARCHITECTURE
text
┌─────────────────────────┐
│   Microphone Input      │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│ speech_recognition_node │ (Google API)
└──────────┬──────────────┘
           │ publishes to /recognized_text
           ▼
┌─────────────────────────┐
│      nlp_node           │ (Intent/Entity extraction)
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│ dialogue_management_node│ (Conversation logic)
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│      tts_node           │ (Action client)
└──────────┬──────────────┘
           │ calls action
           ▼
┌─────────────────────────┐
│  parler_tts_server      │ (Parler TTS inference)
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│    Audio Output         │ (pygame mixer) 
└─────────────────────────┘  **
🌟 Key Features
✅ Real-time Speech Recognition using Google Speech API
✅ High-quality TTS with Parler TTS models
✅ GPU Acceleration support via PyTorch
✅ Multi-language support (English, Japanese)
✅ Voice Customization (34+ speakers, emotions, speed, pitch)
✅ ROS2 Action Server for async TTS requests
✅ Modular Architecture for easy integration
✅ NLP Pipeline for intent recognition
✅ Dialogue Management for conversations

📚 Additional Resources
Parler TTS Documentation: https://github.com/huggingface/parler-tts

Research Paper: Natural language guidance of high-fidelity text-to-speech

SpeechRecognition Library: https://github.com/Uberi/speech_recognition

ROS2 Humble Docs: https://docs.ros.org/en/humble/

## 👤 Author

**Naman Harshwal**
- GitHub: [@namanharshwal](https://github.com/namanharshwal)
- Email: 142438943+Naman-Harshwal@users.noreply.github.com

🤝 Contributing
Issues and pull requests are welcome! This project is actively maintained for robotics competitions and research.

📄 License
This project is licensed under the Apache License 2.0.
