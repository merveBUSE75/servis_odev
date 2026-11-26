import sys

import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanIstemci(Node):
    def __init__(self):
        super().__init__('rectangle_area_client')
        self.cli = self.create_client(
            RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('RectangleArea servisi bekleniyor...')

    def istek_gonder(self, width, height):
        req = RectangleArea.Request()
        req.width = float(width)
        req.height = float(height)
        return self.cli.call_async(req)


def main(args=None):
    rclpy.init(args=args)
    if len(sys.argv) < 3:
        print('Kullanım: ros2 run alan_py area_client <genislik> <yukseklik>')
        return

    node = AlanIstemci()
    width = float(sys.argv[1])
    height = float(sys.argv[2])
    future = node.istek_gonder(width, height)
    rclpy.spin_until_future_complete(node, future)

    if future.result() is not None:
        sonuc = future.result()
        if sonuc.success:
            node.get_logger().info(
                f'Genişlik={width}, Yükseklik={height} -> Alan={sonuc.area}')
        else:
            node.get_logger().warn(
                f'İstek reddedildi (Genişlik={width}, Yükseklik={height}). Pozitif değer girin.')
    else:
        node.get_logger().error('Servis çağrısı başarısız oldu.')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
