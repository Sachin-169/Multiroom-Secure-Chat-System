# Multiroom-Secure-Chat-System
Multiroom Secure Chat System

 Overview

This project is a Computer Networks mini project that implements a multi-room chat system with secure communication and file transfer features. It demonstrates the use of socket programming, SSH, SSL/TLS encryption, and network performance analysis.

⸻

 Features

*  Multi-client chat system
*  Multi-room communication support
*  File transfer using sockets
*  Secure file transfer using SSH (Paramiko)
*  SSL/TLS encrypted communication
*  Latency measurement and graph plotting

⸻

 Technologies Used

* Python
* Socket Programming (TCP)
* Paramiko (SSH)
* SSL/TLS (Python ssl module)
* Matplotlib (Graph plotting)

⸻

 Project Structure
CNMiniproject/
│── client.py
│── server.py
│── ssl_client.py
│── ssl_server.py
│── graph.py
│── README.md
│── cert.pem
│── key.pem

⚙️ How to Run

▶️ Normal Chat

1. Start server: python3 server.py
2. Start clients (in different terminals): python3 client.py

Enter Server IP: localhost
Room: room1
Username: user1

File Transfer: /file filename.txt
SSH File Transfer: /sshfile filename.txt

1. Start SSL server: python3 ssl_server.py
2. Start SSL clients: python3 ssl_client.py
  
Generate Graph
After running chat and generating latency: python3 graph.py

 Results

* Normal chat shows lower latency
* SSL chat shows higher latency due to encryption overhead
* Graph compares performance between secure and non-secure communication

⸻

 Concepts Demonstrated

* Client-Server Architecture
* TCP Socket Communication
* Multithreading
* Secure Communication (SSL/TLS, SSH)
* Network Performance Analysis

⸻

 Conclusion

This project successfully demonstrates a secure and scalable chat system with performance evaluation. It highlights the trade-off between security and latency, which is a key concept in computer networks.
