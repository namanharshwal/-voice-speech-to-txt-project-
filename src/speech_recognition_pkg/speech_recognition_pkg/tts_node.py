import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import pyttsx3

class TextToSpeechNode(Node):
    def __init__(self):
        super().__init__('tts_node')
        self.subscription = self.create_subscription(
            String,
            'response_text',
            self.listener_callback,
            10)
        self.engine = pyttsx3.init()
        # Set properties for clearer voice
        self.engine.setProperty('rate', 150)   # Speed percent (default: 200)
        self.engine.setProperty('volume', 0.9) # Volume (0-1)
        # Optional: Set voice (if multiple voices are available)
        voices = self.engine.getProperty('voices')
        # Select a voice by index (0 for male, 1 for female, etc.)
        self.engine.setProperty('voice', voices[0].id)

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')
        self.engine.say(msg.data)
        self.engine.runAndWait()

def main(args=None):
    rclpy.init(args=args)
    node = TextToSpeechNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
