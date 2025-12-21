5.0 Networking and Protocol Design 

5.1 Protocol 

What is HTTP and HTTPS ? Hypertext transfer protocol (HTTP) is a protocol or set of communication rules for client-server communication. When you visit a website, your browser sends a HTTP request to the web server, which responds with an HTTP response. The web server and your browser exchange data as plaintext. In short, HTTP protocol is the underlying technology that powers network communication. As the name suggests, hypertext transfer protocol secure (HTTPS) is a more secure version or an extension of HTTP. In HTTPS, the browser and server establish a secure, encrypted connection before transferring data.(amazon,2025) 

 

MQTT is a client-server protocol designed for the Internet of Things (although it wasn’t called that at the time), with publish-subscribe messaging as its core. The MQTT server, also known as the MQTT broker, allows you to inspect and manage connected IoT devices and messages.  (Cragges.I , 2022) 

 

CoAP (The Constrained Application Protocol) is also a client-server protocol designed for the Internet of Things. It too targets constrained devices, but is modeled on the World Wide Web of resources (URIs) and HTTP. (Cragges.I , 2022) 

 

MQTT is a layer over TCP, whereas CoAP works over UDP. Some features of TCP that are not in UDP, such as fragmentation, have to be re-implemented in CoAP.  (Cragges.I , 2022) 

 

The Smart Parking System uses the HTTPS as its primary communication protocol. HTTPS was chosen due to its simplicity, widespread support, and seamless compatibility with cloud-based services such as Firebase and circuit Digest APIs. Compared to MQTT or CoAP, HTTP is more suitable for this project because it allows straightforward integration with web servers, image-processing APIs, and mobile applications without requiring additional brokers or lightweight messaging servers. 

 

While MQTT is efficient for low-bandwidth sensor networks and CoAP is optimized for constrained devices, the Raspberry Pi 5 has sufficient processing power and network capability to support HTTP communication. HTTPS further enhances security by encrypting data transmission using Transport Layer Security (TLS), making it appropriate for transferring sensitive information such as vehicle license plate data and parking occupancy status. 

5.2 Local and Cloud Data Handling, Visualization, and Dashboards 

The Smart Parking System is a hybrid data management approach that blends cloud-based storage and visualization with local processing on the Raspberry Pi. This method allows for centralized data access and real-time monitoring while guaranteeing low-latency operation. 

 

To determine parking spot occupancy at the local level, the Raspberry Pi 5 analyzes raw sensor data gathered from infrared and ultrasonic sensors. Decisions about parking availability are made locally, and LED indications are instantly updated to give visible feedback in real time. This reduces the need for network connectivity for essential system operations and guarantees uninterrupted functioning even in the event of brief network outages. 

 

Processed parking status information and license plate recognition outcomes are safely sent over HTTPS to the Firebase Realtime Database at the cloud level. Timestamps, vehicle data, and parking occupancy records are all centrally stored on the cloud platform. Scalability for future system expansion, remote accessibility, and durable data retention are all made possible by cloud-based storage. 

 

A mobile dashboard app that displays real-time parking data is linked to Firebase for data visualization. Users may remotely check parking status thanks to the dashboard's user-friendly visual depiction of available and occupied parking spaces. Updates from the Raspberry Pi are instantaneously reflected on the dashboard without the need for a manual refresh thanks to Firebase's real-time synchronization feature. 

 
