# Keylogger
A Python-based educational project demonstrating client-server communication for remote keylogging. The client captures keystrokes using pynput and sends them to a TCP server that logs inputs in real time. Built for learning socket programming and cybersecurity concepts only.
🖥️ Project: Remote Keylogger (Client-Server Communication)
📘 Description

This project demonstrates a basic client-server architecture for capturing and transmitting keyboard input across a network using Python’s socket and pynput libraries. It was developed for educational and cybersecurity learning purposes, showcasing how remote data transmission works and how attackers may misuse such techniques — helping security learners understand defensive and detection mechanisms.

The setup includes:

Server (server.py) — Listens for incoming client connections, receives keystroke data, and logs it into a local text file (keylog.txt).

Client (client.py) — Monitors keystrokes on the host system using pynput and sends the captured input to the connected server in real-time.

⚙️ Features

Implements TCP socket communication between client and server.

Logs all captured keystrokes into a file for analysis (keylog.txt).

Demonstrates real-time data streaming from client to server.

Helps understand network-based data collection and threat simulation for blue team defense training.

🧠 Learning Objectives

Understand how keylogging and remote input capture work at the network level.

Learn socket programming and client-server communication in Python.

Explore how security professionals can detect, prevent, and monitor unauthorized data exfiltration.

Gain insight into ethical hacking practices and malware analysis fundamentals.

🛠️ Technologies Used

Python 3

pynput (for keyboard event handling)

socket (for TCP communication)

subprocess & sys (for dependency management)

⚠️ Disclaimer

This project is strictly for educational and ethical research purposes only.
Do not deploy or use it on any system without explicit authorization. Misuse of this code for malicious activity is illegal and against cybersecurity ethics.
