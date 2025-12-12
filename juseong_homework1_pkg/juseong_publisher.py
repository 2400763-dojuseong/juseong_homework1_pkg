import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class JuseongPublisher(Node):

    def __init__(self):
        # 노드 이름: 본인 영문이름 포함 (JuseongPublisher)
        super().__init__('JuseongPublisher')
        
        # 토픽 명칭: 본인 영문이름 포함 (JuseongTopic)
        self.publisher_ = self.create_publisher(String, 'JuseongTopic', 10)
        
        timer_period = 1.0  # 1초마다 발행
        self.timer = self.create_timer(timer_period, self.timer_callback)
        
        # 데이터 초기값 설정 (String, Integer, Float64 조건 만족)
        self.my_string = "Juseong"
        self.my_int = 0
        self.my_float = 0.0

    def timer_callback(self):
        msg = String()
        
        # String + Integer + Float64를 하나의 문자열로 합쳐서 전송
        msg.data = f"Name: {self.my_string} | Int: {self.my_int} | Float: {self.my_float:.2f}"
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        
        # 값 변화 (정수는 1씩, 실수는 0.5씩 증가)
        self.my_int += 1
        self.my_float += 0.5

def main(args=None):
    rclpy.init(args=args)
    juseong_publisher = JuseongPublisher()
    rclpy.spin(juseong_publisher)
    juseong_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
