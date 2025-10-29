import rclpy
from rclpy.node import Node
from cv_bridge import CvBridge
from picamera2 import Picamera2
from sensor_msgs.msg import CompressedImage

class CameraPublisher(Node):
    def __init__(self):
        super().__init__('camera_publisher')
        self.publisher_ = self.create_publisher(CompressedImage, 'image_raw', 10)

        self.get_logger().info('Iniciando Picamera2...')
        try:
            self.picam2 = Picamera2()
            self.config = self.picam2.create_video_configuration(main={"size": (640, 480)})
            self.picam2.configure(self.config)
            self.picam2.start()
            self.get_logger().info('Câmera iniciada com sucesso.')
        except Exception as e:
            self.get_logger().error(f'Falha ao iniciar câmera: {e}')
            try: self.picam2.close()
            except: pass
            rclpy.shutdown()
            return

        self.bridge = CvBridge()
        self.timer = self.create_timer(0.05, self.timer_callback)

    def timer_callback(self):
        try:
            im = self.picam2.capture_array()
            ros_image = self.bridge.cv2_to_compressed_imgmsg(im, dst_format='jpeg')
            ros_image.header.stamp = self.get_clock().now().to_msg()
            ros_image.header.frame_id = "camera"
            self.publisher_.publish(ros_image)
        except Exception as e:
            self.get_logger().warn(f'Falha ao capturar/publicar frame: {e}')

    def shutdown(self):
        self.get_logger().info('Desligando câmera...')
        self.picam2.stop()
        self.picam2.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    camera_publisher = CameraPublisher()
    if rclpy.ok():
        try:
            rclpy.spin(camera_publisher)
        except KeyboardInterrupt:
            pass
        finally:
            camera_publisher.shutdown()
            rclpy.shutdown()

if __name__ == '__main__':
    main()
