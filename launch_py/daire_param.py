import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__('daire_param')
        self.declare_parameter('hiz', 2.0)
        self.declare_parameter('acisal_hiz', 1.8)
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = float(self.get_parameter('hiz').value)
        msg.angular.z = float(self.get_parameter('acisal_hiz').value)
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
