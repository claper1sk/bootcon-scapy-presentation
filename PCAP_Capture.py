from scapy.all import *
from datetime import datetime

# function to capture packets unfiltered
def Capture_no_filter(frame_count):
    print("Capturing packets....")
    file_name=r'Outputs\Unfiltered Captures\\' + datetime.now().strftime('%d%m%Y_%H%M%S') + ".pcap"
    wrpcap(file_name, sniff(count=frame_count))
    print("Packets saved to " + file_name)

# function to capture packets filtered
def Capture_filtered(filter_rules,frame_count):
    print("Capturing packets....")
    file_name=r'Outputs\Filtered Captures\\' + datetime.now().strftime('%d%m%Y_%H%M%S') + ".pcap"
    wrpcap(file_name, sniff(filter=filter_rules,count=frame_count))
    print("Packets saved to " + file_name)
