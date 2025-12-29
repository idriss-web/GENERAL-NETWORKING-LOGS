import logging
from scapy.all import sniff
import psutil
from scapy.layers.http import HTTPRequest, HTTPResponse


def setup_logger():
    logger = logging.getLogger("NetworkLogger")
    logger.setLevel(logging.DEBUG)
    file_handler = logging.FileHandler("network_requests.log")
    file_handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter('%(asctime)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger


logger = setup_logger()


def packet_callback(packet):
    if packet.haslayer(HTTPRequest):
        method = packet[HTTPRequest].Method.decode()
        host = packet[HTTPRequest].Host.decode()
        path = packet[HTTPRequest].Path.decode()
        logger.info(f"Request: {method} {host}{path}")
        
    elif packet.haslayer(HTTPResponse):
        status_code = packet[HTTPResponse].Status_Code.decode()
        logger.info(f"Response: Status Code: {status_code}")


def list_interfaces():
    interfaces = psutil.net_if_addrs()
    real_interfaces = [iface for iface in interfaces.keys()]
    return real_interfaces


def start_sniffing(interface):
    print(f"Starting sniffing on interface: {interface}")
    sniff(filter="tcp port 80", prn=packet_callback, store=0, iface=interface)


def choose_interface():
    interfaces = list_interfaces()
    if not interfaces:
        print("No network interfaces found.")
        return None

    print("Available Network Interfaces:")
    for i, iface in enumerate(interfaces, 1):
        print(f"{i}. {iface}")

    choice = input(f"Choose an interface by number (1-{len(interfaces)}): ")
    
    try:
        choice = int(choice)
        if 1 <= choice <= len(interfaces):
            return interfaces[choice - 1]
        else:
            print("Invalid choice. Please choose a valid number.")
            return None
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None


if __name__ == "__main__":
    interface = None
    while not interface:
        interface = choose_interface()
    
    start_sniffing(interface)
