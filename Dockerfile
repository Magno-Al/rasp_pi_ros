FROM ros:humble-ros-base

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    git \
    nano \
    ros-humble-camera-info-manager \
    ros-humble-v4l2-camera \
    ros-humble-image-transport \
    ros-humble-camera-ros \
    python3-pip \
    libcap-dev \
    python3-libcamera \
    ros-humble-cv-bridge \
    && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN pip3 install picamera2


COPY ./ros_entrypoint.sh /
RUN chmod +x /ros_entrypoint.sh
ENTRYPOINT ["/ros_entrypoint.sh"]

CMD ["bash"]
