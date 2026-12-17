# İki Kaplumbağa Launch Dosyası

Bu paket, ROS 2 Humble üzerinde turtlesim_node ve daire_param düğümlerini kt1 ve kt2 namespace leriyle iki kez başlatan iki_kaplumbaga.launch.py dosyasını içerir.

## Derleme

    cd /workspace/ros2_ws
    colcon build --packages-select launch_py
    source install/setup.bash

## Çalıştırma

    ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=3.5

## Grafiği Görüntüleme

 ![rqt_graph](<Ekran Görüntüsü - 2026-12-17 22-49-15.png>)

## Uygulama Çıktısı (İki Kaplumbağa)

<img src="Ekran%20Görüntü%20-%202026-12-17%2022-43-34.png" width="700">
