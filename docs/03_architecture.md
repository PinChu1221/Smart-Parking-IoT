# 3.0 System Design and Architecture

## 3.1 Overall System Architecture
This section presents the overall design of the Smart Parking System, including its system architecture, hardware and software components used, communication protocols and data flow. In this system, a four-layer IoT architecture (Perception, Network, Application, Security) is used as a framework in guiding the selections and integrations of components at each layer.

<p align="center">
  <img src="https://github.com/user-attachments/assets/06f5021b-2913-4f86-9150-6406e7b31cac" alt="Simplified Data Flow Diagram">
</p>

<p align="center"><b>Figure 2:</b> Simplified data flow of the Smart Parking System</p>

**Figure 2:** Simplified data flow of the Smart Parking System

---

## 3.1.1 Perception Layer
The perception layer is responsible for collecting data from the physical world; it plays an extremely crucial role as it provides input for further analysis at higher layers (Device Authority, 2024). The system uses sensing devices, i.e., ultrasonic sensors, IR emitter and receiver, and camera module.
Ultrasonic sensors are installed at each parking slot to measure the distance between sensor and vehicle. Based on a defined threshold value, the system determines if a parking slot is “occupied” or “unoccupied”. According to the processed value, the result is displayed through visual indicators using LED lights, with “RED” being “occupied”, and “GREEN” being "unoccupied”. 
A Raspberry Pi Camera Module 3 is used to capture images entering a parking lot, in which IR emitter and receiver helped in detecting vehicle movement, thus enabling the trigger of image capture.

## 3.1.2 Network Layer
The network layer transmits data collected from Perception Layer to other cloud platforms, in this case, an API server and Firebase database. In the system, Wi-Fi communication is adopted as the networking technology, based on factors such as its availability and convenience of use. 
As Wi-Fi infrastructure is widely available in indoor and semi-indoor environments, e.g., shopping malls, office buildings, or other public parking facilities, this makes Wi-Fi network a good choice for the system since it eliminates the need for additional networking hardware or subscription-based services.
Besides, from a scalability standpoint, Wi-Fi is able to support many devices within a localised area, which makes it suitable for expanding the system to include additional parking lots, sensors, or cameras in the future.

## 3.1.3 Application Layer
The application layer is responsible for data presentation. Unlike current parking systems which rely solely on physical light indicators within the parking facility, the Smart Parking System improves upon the present system by providing a mobile app dashboard built using Flutter for real-time parking occupancy visualisation.
In this system, processed data from perception and network layer (parking slot status, vehicle entry records, and timestamps) are stored in Firebase database. The mobile application would continuously retrieve the latest data from the database and provide visualisation in a user-friendly interface. This ensures that users always have up-to-date access to parking information, thereby eliminating the need for drivers to circulate within a parking lot for empty spaces based solely on on-site LED indicators.

## 3.1.4 Security Layer
The security layer is important for protecting data during transmission and preventing information from being accessed or modified by unauthorised party. In the system, processed sensors’ data are transmitted from the Raspberry Pi to the Firebase cloud database using the HTTPS protocol.
HTTPS is used because it encrypts data before transmission. This prevents the data from being communicated in plain text, which leaves them susceptible to packet sniffing. By using HTTPS, the system ensures that the data received by the Firebase database remains unchanged, thus is able to display accurate visualisation through the mobile application (Cloudfare, 2025).

## 3.2 Hardware, Communication Protocols and Data Flow
## 3.2.1 Hardware Components

| Hardware Component | Description | Quantity |
|------------------|-------------|----------|
| Raspberry Pi 5 | Primary processing unit that collects sensor data, performs local processing, and communicates with the Firebase cloud database. | 1 |
| Raspberry Pi Camera Module 3 | Captures images of vehicles entering the parking area for license plate recognition. | 1 |
| IR Emitter | Emits infrared signals to detect vehicle movement at the parking entrance. | 1 |
| IR Receiver | Receives infrared signals and detects interruptions caused by passing vehicles. | 1 |
| Ultrasonic Sensor | Measures distance between the sensor and vehicle to determine parking slot occupancy. | 2 |
| LED Light | Displays parking slot occupancy status using visual indicators (red = occupied, green = available). | 2 |
| Resistor | Limits current flow to LED indicators to prevent damage to GPIO pins and LEDs. | 2 |

<p align="center"><b>Table 1:</b> Hardware components used and their description</p>

---

## 3.2.2 Communication Protocols
Data transmission is carried out using the HTTPS protocol, as this ensures a reliability of parking-related data. By using this protocol, the system is also able to maintain compatibility with cloud-based services and APIs. (see Section 5.1 for more detail)

## 3.2.3 Data Flow
This section shows the simplified data flow of Smart Parking System starting from when a vehicle arrives at a parking lot and occupied a parking space, which then cause a change in parking occupancy. After that, updates occur in the database and are reflected on mobile application. The process repeats when a user view parking lots occupancy through the mobile application remotely before heading to the location.

<p align="center">
  <img src="https://github.com/user-attachments/assets/3e34c963-dc82-4bef-bd72-8ff7fb49c78d" 
       alt="Overall System Architecture" 
       width="548" height="584">
</p>

<p align="center"><b>Figure 2:</b> Simplified data flow of the Smart Parking System</p>

---

## 4.0 Implementation Details
This section describes how the Smart Parking System was implemented, focusing on the circuit connections, code modules, and software tools used. It also presents the prototype and test environment used to validate the system functionality.
## 4.1 Hardware Implementation (Circuit Connections)
The Smart Parking System is built with Raspberry Pi as the main control unit. It was chosen as it offers sufficient processing capabilities for handling sensor data and image capture, as well as 40 GPIO pins that enables easy connection to external components (Ravikiran, 2025). For simple understanding, the hardware consists of three main subsystems, i.e., detection, indication and imaging.
Firstly, the detection subsystem consists of two ultrasonic sensors (HC-SR04). The sensors are used to measure the distance between sensor and vehicle. Each sensor uses one GPIO output pin to send a trigger signal and one GPIO pin to receive the echo signal. The distance values measured and obtained from the sensors are later processed in a program to determine if a parking spot is occupied. Additionally, an IR emitter and receiver pair is placed at the parking entrance to detect as a vehicle passes through the camera. This event is then used as a trigger to start image capture.
The indication subsystem provides visual feedback on parking availability with LED indicators which are connected to the GPIO pins of Raspberry Pi through resistors to limit current flow. They are controlled by a program to display parking slot status using red and green LEDs.
Finally, the imaging subsystem uses the Raspberry Pi Camera Module 3, which is also connected to the Raspberry Pi via the Camera Serial Interface (CSI) port. This interface supports high-speed data transfer which is useful for capturing clear images for number plates logging and further processing. 

## 4.2 Code Module

## 4.2.1 Occupancy Detection and Visual Feedback
The software logic of occupancy detection is implemented using the gpiozero library, which provides an easy way for interacting with the Raspberry Pi’s hardware components. The code module is structured around a continuous monitoring loop of ultrasonic sensors and LED lights. During operation, the script would first initialise the sensors and LEDs on their respective GPIO pins and enters a polling cycle. Within the loop, the system constantly retrieves the distance measurement from the ultrasonic sensors and compares against a defined threshold value. This comparison would then result in determining parking spots occupancy status.
As the measured distance falls below the threshold value, the program activates the Red Led and deactivates the Green Led, and vice versa. To maintain system maintainability and resource conflicts, the implementation includes a robust cleanup routine within a try…finally code block. This is to ensure that all GPIO resources would be properly released after usage and the LEDs are powered down when the program is terminated or interrupted, making the hardware a safe state for subsequent operations.

## 4.2.2 License Plate Recognition and Camera Module - need help with 4.2.2, 4.3 & 4.4
## 4.3 Software Tools

## 4.4 Prototypes and Test Environment
- Screenshots or photos of the prototype and test environment

---
