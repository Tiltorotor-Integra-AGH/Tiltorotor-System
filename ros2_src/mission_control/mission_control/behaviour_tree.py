import rclpy
from rclpy.lifecycle import State, TransitionCallbackReturn, Node

import py_trees

class TiltrotorBehaviourTree(Node):
    def __init__(self, node_name, **kwargs):
        super().__init__(node_name, **kwargs)

    def on_configure(self, state):

        return super().on_configure(state)
    
    def on_activate(self, state):

        return super().on_activate(state)
    
    def on_deactivate(self, state):

        return super().on_deactivate(state)
    
    def on_shutdown(self, state):

        return super().on_shutdown(state)
    
    def main(args=None) -> None:
        rclpy.init()
        lifecycle_node = TiltrotorBehaviourTree('behaviour_tree')
        rclpy.spin(lifecycle_node)
        rclpy.shutdown()

    if __name__ == "__main__":
        main()