import rclpy

def main():
    # print('Hi from pkg02_helloworld_py.')
    rclpy.init()
    node = rclpy.create_node("helloworld_node_py")
    node.get_logger().info("hello world!(python)")
    rclpy.shutdown()


if __name__ == '__main__':
    main()
