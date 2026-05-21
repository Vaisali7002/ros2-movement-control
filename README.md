# ROS2 Movement Command System

## Overview
This project demonstrates a ROS2 publisher-subscriber communication system developed using ROS2 Humble on Ubuntu 22.04.

The publisher node continuously publishes robotic movement commands:
- FORWARD
- LEFT
- RIGHT
- STOP

The subscriber node listens to the topic and executes only the FORWARD command while ignoring all other commands.

---

## Technologies Used
- Ubuntu 22.04
- ROS2 Humble
- Python
- ROS2 Publisher-Subscriber Architecture

---

## Topic Information

| Topic Name | Message Type |
|------------|--------------|
| /movement_command | std_msgs/String |

---

## Features
- ROS2 publisher node
- ROS2 subscriber node
- Conditional command execution
- Topic-based communication
- Real-time message exchange

---

## Run Publisher

```bash
ros2 run movement_pkg publisher
```

## Run Subscriber

```bash
ros2 run movement_pkg subscriber
```

---

## Project Structure

```text
movement_pkg/
├── publisher_node.py
├── subscriber_node.py
```
