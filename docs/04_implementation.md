
# 4.0 Implementation Details
This section describes how the Smart Parking System was implemented, focusing on the circuit connections, code modules, and software tools used. It also presents the prototype and test environment used to validate the system functionality.
## 4.1 Hardware Implementation (Circuit Connections)
The Smart Parking System is built with Raspberry Pi as the main control unit. It was chosen as it offers sufficient processing capabilities for handling sensor data and image capture, as well as 40 GPIO pins that enables easy connection to external components (Ravikiran, 2025). For simple understanding, the hardware consists of three main subsystems, i.e., detection, indication and imaging.
Firstly, the detection subsystem consists of two ultrasonic sensors (HC-SR04). The sensors are used to measure the distance between sensor and vehicle. Each sensor uses one GPIO output pin to send a trigger signal and one GPIO pin to receive the echo signal. The distance values measured and obtained from the sensors are later processed in a program to determine if a parking spot is occupied. Additionally, an IR emitter and receiver pair is placed at the parking entrance to detect as a vehicle passes through the camera. This event is then used as a trigger to start image capture.
The indication subsystem provides visual feedback on parking availability with LED indicators which are connected to the GPIO pins of Raspberry Pi through resistors to limit current flow. They are controlled by a program to display parking slot status using red and green LEDs.
Finally, the imaging subsystem uses the Raspberry Pi Camera Module 3, which is also connected to the Raspberry Pi via the Camera Serial Interface (CSI) port. This interface supports high-speed data transfer which is useful for capturing clear images for number plates logging and further processing. 

## 4.2 Code Module

## 4.2.1 Occupancy Detection and Visual Feedback
The software logic of occupancy detection is implemented using the `gpiozero` library, which provides an easy way for interacting with the Raspberry Pi’s hardware components. The code module is structured around a continuous monitoring loop of ultrasonic sensors and LED lights. During operation, the script would first initialise the sensors and LEDs on their respective GPIO pins and enters a polling cycle. Within the loop, the system constantly retrieves the distance measurement from the ultrasonic sensors and compares against a defined threshold value. This comparison would then result in determining parking spots occupancy status.
As the measured distance falls below the threshold value, the program activates the Red Led and deactivates the Green Led, and vice versa. To maintain system maintainability and resource conflicts, the implementation includes a robust cleanup routine within a `try…finally` code block. This is to ensure that all GPIO resources would be properly released after usage and the LEDs are powered down when the program is terminated or interrupted, making the hardware a safe state for subsequent operations.

## 4.2.2 License Plate Recognition and Camera Module - need help with 4.2.2, 4.3 & 4.4
## 4.3 Software Tools

## 4.4 Prototypes and Test Environment
- Screenshots or photos of the prototype and test environment

---
