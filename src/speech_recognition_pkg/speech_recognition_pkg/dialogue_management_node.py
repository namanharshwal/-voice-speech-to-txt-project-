import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class DialogueManagementNode(Node):
    def __init__(self):
        super().__init__('dialogue_management_node')
        self.subscription = self.create_subscription(
            String,
            'nlp_response',
            self.listener_callback,
            10)
        self.publisher = self.create_publisher(String, 'response_text', 10)

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')
        response = String()
        if 'POSITIVE' in msg.data:
            response.data = "Great to hear that! How else can I assist you?"
        elif 'NEGATIVE' in msg.data:
            response.data = "I'm sorry to hear that. Is there anything I can do to help?"
        elif 'MUSIC' in msg.data:
            response.data = "I can help you with music recommendations. What genre do you like?"
        else:
            response.data = "How can I assist you today?"
        self.publisher.publish(response)

def main(args=None):
    rclpy.init(args=args)
    node = DialogueManagementNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
