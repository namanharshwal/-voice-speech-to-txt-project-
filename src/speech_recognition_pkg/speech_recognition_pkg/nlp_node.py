import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from transformers import pipeline

class NLPNode(Node):
    def __init__(self):
        super().__init__('nlp_node')
        self.subscription = self.create_subscription(
            String,
            'recognized_text',
            self.listener_callback,
            10)
        self.publisher = self.create_publisher(String, 'nlp_response', 10)
        self.classifier = pipeline('text-classification', model='distilbert-base-uncased-finetuned-sst-2-english')

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')
        result = self.classifier(msg.data)[0]
        response = String()
        response.data = f"Intent: {result['label']}, Confidence: {result['score']:.2f}"
        self.publisher.publish(response)

def main(args=None):
    rclpy.init(args=args)
    node = NLPNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
