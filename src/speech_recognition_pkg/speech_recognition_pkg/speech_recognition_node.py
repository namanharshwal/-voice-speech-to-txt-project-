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

def main(args=None):
    rclpy.init(args=args)
    node = SpeechRecognitionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
