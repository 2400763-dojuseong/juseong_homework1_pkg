import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class JuseongSubscriber(Node):

    def __init__(self):
        super().__init__('JuseongSubscriber')
        self.subscription = self.create_subscription(
            String,
            'JuseongTopic',
            self.listener_callback,
            10)
        self.subscription

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard from Juseong: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    juseong_subscriber = JuseongSubscriber()
    rclpy.spin(juseong_subscriber)
    juseong_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
