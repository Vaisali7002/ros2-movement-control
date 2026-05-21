SUBSCRIBER NODE CODE
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MovementSubscriber(Node):

    def __init__(self):
        super().__init__('movement_subscriber')

        self.subscription = self.create_subscription(
            String,
            'movement_command',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):

        if msg.data == "FORWARD":
            self.get_logger().info(f'Received and Executing: {msg.data}')
        else:
            self.get_logger().info(f'Ignored: {msg.data}')


def main(args=None):
    rclpy.init(args=args)

    node = MovementSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
