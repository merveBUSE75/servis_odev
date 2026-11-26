# RectangleArea ROS 2 Servisi

Bu depo `alan_interfaces` (`RectangleArea.srv`) ve `alan_py` (`area_server`, `area_client`) paketlerini içerir.

## Derleme ve Ortam
```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source ~/ros2_ws/install/setup.bash
