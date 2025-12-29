Network Traffic Logger

This project is a Python script that captures and logs HTTP requests and responses from your network interface. The script uses Scapy for packet sniffing and logs the captured data into a file. It provides the ability to select a network interface, making it suitable for different network setups.

Requirements:
- Python 3.x
- Scapy
- psutil
- Npcap (on Windows)

Installation:
1. Install the required Python libraries:
    pip install scapy psutil

2. On Windows, you must install Npcap:
    - Download and install Npcap from https://nmap.org/npcap/
    - During installation, check the option to install Npcap in WinPcap API-compatible Mode.

Usage:
1. Run the script:
    python network_sniffer.py

2. The script will display a list of available network interfaces on your system. Select one of the interfaces by entering the corresponding number.

3. Once an interface is selected, the script will start sniffing HTTP traffic on that interface. It captures HTTP requests and responses and logs the following information:
    - HTTP method (GET, POST, etc.)
    - Host and path for the request
    - HTTP status code for the response

4. The captured data is logged into a file named "network_requests.log" in the same directory.

Logs:
The log file will contain the following details:
- Request: HTTP method, host, and path
- Response: HTTP status code

Example log entry:
2025-12-28 15:45:12,123 - Request: GET www.example.com /index.html
2025-12-28 15:45:12,456 - Response: Status Code: 200

Permissions:
- On Linux/macOS, you may need to run the script with root privileges to capture packets:
    sudo python3 network_sniffer.py
- On Windows, run the script as Administrator if necessary to allow packet sniffing.

Notes:
- This script only captures HTTP traffic (port 80). You can modify the sniff filter if you need to capture other types of network traffic.
- Be cautious when sniffing networks, especially on shared or public networks, as it may capture sensitive information.
