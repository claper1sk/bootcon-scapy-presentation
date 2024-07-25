from scapy.all import *
def arp_sniffer():
    # target = "Qualcomm QCA9377 802.11ac Wireless Adapter"
    target = "Intel(R) Wi-Fi 6 AX200 160MHz"

    print("\n     The default view of ARP requests\n")
    pkt1= sniff(iface=target , count=5, filter="arp")
    pkt1.summary() # Default view
    print("\n     The modified view of ARP requests for user friendly\n")

    def arp_display(capture): # Modified View
        
        if capture[ARP].op == 1:  # Request
            return f"Request: {capture[ARP].psrc} is asking about {capture[ARP].pdst}"
        if capture[ARP].op == 2:  # Response
            return f"*Response: {capture[ARP].hwsrc} has address {capture[ARP].psrc}"
        
    pkt = sniff(iface=target, prn=arp_display , filter="arp" , count=5) # sniff packets