# -voice-speech-to-txt-project-
🏗️ System Architecture
text
┌─────────────────────────────────────────────────────────────┐
│                    VOICE INTERACTION SYSTEM                  │
└─────────────────────────────────────────────────────────────┘

    Microphone Input
          ↓
┌──────────────────────────┐
│ speech_recognition_node   │ ← Google Speech API
└──────────┬───────────────┘
           │ /recognized_text (std_msgs/String)
           ↓
┌──────────────────────────┐
│      nlp_node            │ ← Intent & Entity Extraction
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│ dialogue_management_node │ ← Conversation Logic
└──────────┬───────────────┘
           │ Action Call
           ↓
┌──────────────────────────┐
│    tts_node (Client)     │
└──────────┬───────────────┘
           │
           ↓
┌──────────────────────────┐
│ parler_tts_server        │ ← Parler TTS + PyTorch
└──────────┬───────────────┘
           ↓
    Audio Output (Speakers)
📦 Package Structure
text
-voice-speech-to-txt-project-/
├── LICENSE                     # Apache-2.0 License
├── README.md                   # Project overview
└── src/
    ├── parler_tts_ros/         # Text-to-Speech Package
    │   ├── launch/
    │   │   └── parler_tts_server.launch.py
    │   ├── parler_tts_ros/
    │   │   ├── __init__.py
    │   │   ├── model_download.py
    │   │   ├── parler_tts_client.py
    │   │   └── parler_tts_server.py (360 lines - Main TTS)
    │   ├── resource/
    │   ├── test/
    │   ├── install.sh          # Dependency installation script
    │   ├── LICENSE
    │   ├── package.xml
    │   ├── README.md           # Detailed TTS documentation
    │   ├── setup.cfg
    │   └── setup.py
    │
    └── speech_recognition_pkg/  # Speech Recognition Package
        ├── launch/
        │   └── chatbot_launch.py
        ├── speech_recognition_pkg/
        │   ├── __init__.py
        │   ├── dialogue_management_node.py
        │   ├── nlp_node.py
        │   ├── speech_recognition_node.py (35 lines - Main STT)
        │   └── tts_node.py
        ├── resource/
        ├── test/
        ├── package.xml
        ├── setup.cfg
        └── setup.py
⚙️ System Requirements
Environment
Component	Version
OS	Ubuntu 22.04 (Jammy Jellyfish)
ROS2	Humble Hawksbill
Python	3.10
Hardware	Microphone, Speakers/Audio Output
Optional	NVIDIA GPU (for faster TTS inference)
Hardware Notes
Microphone: Any USB or built-in microphone

GPU: CUDA-compatible GPU significantly speeds up TTS (10-50x faster)

CPU-only mode: Works but slower; use parler-tiny-v1-jenny model

🚀 Installation Guide
Step 1: Create ROS2 Workspace
bash
mkdir -p ~/colcon_ws/src
cd ~/colcon_ws/src
Step 2: Clone Repository
bash
git clone https://github.com/namanharshwal/-voice-speech-to-txt-project-.git
Step 3: Install Parler TTS Dependencies
bash
cd ~/colcon_ws/src/-voice-speech-to-txt-project-/src/parler_tts_ros
bash install.sh
⚠️ Warning: This step takes 5-15 minutes as it:

Installs PyTorch, transformers, and ML libraries

Clones sobits_msgs dependency

May change existing torch installation versions

Step 4: Install Speech Recognition Dependencies
bash
# Install system dependencies for PyAudio
sudo apt-get update
sudo apt-get install -y portaudio19-dev python3-pyaudio

# Install Python packages
pip3 install SpeechRecognition
pip3 install pyaudio
pip3 install pyttsx3
pip3 install spacy

# Download spaCy language model
python3 -m spacy download en_core_web_sm
Step 5: Build Workspace
bash
cd ~/colcon_ws
colcon build --symlink-install
source ~/colcon_ws/install/setup.bash
Step 6: Download TTS Models (CRITICAL!)
bash
ros2 run parler_tts_ros model_download
⚠️ Important: Wait for this to complete (5-20 minutes depending on internet speed). Models are downloaded from HuggingFace Hub.

🎯 Quick Start Usage
Launch Sequence
Terminal 1 - Start TTS Server:

bash
source ~/colcon_ws/install/setup.bash
ros2 launch parler_tts_ros parler_tts_server.launch.py
⏳ Wait for: "Ready to ParlerTTS in: X.XX seconds" message

Terminal 2 - Start Speech Recognition System:

bash
source ~/colcon_ws/install/setup.bash
ros2 launch speech_recognition_pkg chatbot_launch.py
Terminal 3 - Monitor Recognized Text (Optional):

bash
source ~/colcon_ws/install/setup.bash
ros2 topic echo /recognized_text
🔧 Configuration & Customization
Change TTS Voice Model
Edit src/parler_tts_ros/parler_tts_ros/model_download.py:

python
model_name = "parler-tts/parler-tts-mini-v1"  # Change this line
Available Models:

Model	Description	Speaker Options	Best For
parler-tts/parler-tts-mini-v1	Default mini model	34 speakers	Balanced quality/speed
parler-tts/parler-mini-v1-jenny	Jenny voice only	Jenny	Female voice
parler-tts/parler-tts-mini-expresso	Emotional expressions	Jerry, Thomas, Talia, Elisabeth	Emotional speech
parler-tts/parler-tiny-v1-jenny	CPU-optimized	Jenny	CPU-only systems
2121-8/japanese-parler-tts-mini	Japanese language	JSUT	Japanese TTS
Full model list

Customize Voice Characteristics
Edit src/parler_tts_ros/launch/parler_tts_server.launch.py:

python
DeclareLaunchArgument(
    'description',
    default_value='Jenna delivers a slightly expressive and animated speech with a moderate speed and pitch. The recording is of very high quality, with the speaker voice sounding clear and very close up.',
),
Customization Options:

Gender: "A male speaker..." or "A female speaker..."

Specific Speaker: "Alisa. fast speed. Expression is rich..."

Speed: "very slow", "slow", "moderate", "fast", "very fast"

Pitch: "very low pitch", "low pitch", "moderate pitch", "high pitch"

Quality: "very clear audio", "clear audio", "slightly noisy", "very noisy audio"

Emotions (expresso model): "happy", "sad", "confused", "laughing", "whisper", "emphasis"

Example Custom Descriptions:

python
# Fast, energetic female voice
"A female speaker delivers an expressive and animated speech with a fast speed and high pitch. The recording is of very high quality."

# Calm male narrator
"A male speaker delivers a calm and steady speech with a slow speed and low pitch. The audio is very clear."

# Specific speaker (Alisa)
"Alisa. fast speed. Expression is rich. The speaking voice is clear."
Text Input Best Practices
✅ Do:

End sentences with period (.) or Japanese period (。)

Use words: "one, two, three" instead of "1, 2, 3"

Use punctuation for prosody: commas add pauses

Keep sentences reasonable length (5-50 words)

❌ Don't:

Send single-word requests (takes longer to generate)

Use all caps (may affect pronunciation)

Mix languages in one sentence

📊 Dependencies Reference
Python Packages
text
# TTS Core
parler_tts==0.2.3
torch
torchvision
torchaudio
transformers==4.46.1
numpy==1.23.5
soundfile
pygame

# Speech Recognition
SpeechRecognition
pyaudio
pyttsx3

# NLP
spacy
en_core_web_sm

# Japanese Support
rubyinserter
ROS2 Packages
bash
ros-humble-vision-msgs
External Dependencies
sobits_msgs: https://github.com/TeamSOBITS/sobits_msgs

sobits_interfaces: Provides TextToSpeech action definition

🧪 Testing & Troubleshooting
Test Individual Nodes
Test Speech Recognition Only:

bash
ros2 run speech_recognition_pkg speech_recognition_node
Speak into microphone and check terminal output.

Test TTS Server:

bash
# Terminal 1
ros2 launch parler_tts_ros parler_tts_server.launch.py

# Terminal 2 - Send test action goal
ros2 run parler_tts_ros parler_tts_client
Common Issues
1. "ModuleNotFoundError: No module named 'parler_tts'"

bash
pip3 install parler_tts==0.2.3
2. "PyAudio installation failed"

bash
sudo apt-get install portaudio19-dev
pip3 install pyaudio
3. "CUDA out of memory"

Switch to CPU-only model: parler-tiny-v1-jenny

Or reduce batch size in code

4. "Microphone not detected"

bash
# List audio devices
python3 -c "import pyaudio; p = pyaudio.PyAudio(); print([p.get_device_info_by_index(i)['name'] for i in range(p.get_device_count())])"
5. "TTS model not loading"

Ensure model_download completed successfully

Check ~/.cache/huggingface/hub/ for downloaded models

Re-run: ros2 run parler_tts_ros model_download

6. "Google Speech Recognition timeout"

Check internet connection (uses online API)

Adjust timeout in speech_recognition_node.py:

python
audio = self.recognizer.listen(source, timeout=10.0)  # Increase from 5.0
📖 API Reference
Topics
Topic	Type	Description
/recognized_text	std_msgs/String	Published recognized speech text
Actions
Action	Type	Description
/speech_word	sobits_interfaces/action/TextToSpeech	TTS action server
Action Goal:

python
from sobits_interfaces.action import TextToSpeech

goal = TextToSpeech.Goal()
goal.text = "Hello, this is a test."  # Text to synthesize
Action Result:

python
result.success  # bool: True if TTS completed successfully
result.total_time  # float: Total playback time in seconds
Action Feedback:

python
feedback.remaining_time  # float: Remaining playback time
🎓 Advanced Usage
Custom NLP Pipeline
Edit src/speech_recognition_pkg/speech_recognition_pkg/nlp_node.py to add:

Custom intent classification

Named entity recognition

Sentiment analysis

Context management

Dialogue State Management
Modify dialogue_management_node.py for:

Multi-turn conversations

Context tracking

User preference memory

Dynamic response generation

Integration with Robot Systems
python
# Example: Integrate with robot navigation
class VoiceNavigationNode(Node):
    def __init__(self):
        self.subscriber = self.create_subscription(
            String, 
            '/recognized_text', 
            self.voice_callback, 
            10
        )
        # Add navigation action client here
    
    def voice_callback(self, msg):
        if "go to kitchen" in msg.data.lower():
            # Trigger navigation to kitchen waypoint
            pass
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
