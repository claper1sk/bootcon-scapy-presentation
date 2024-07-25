from scapy.all import *
from scapy.layers.inet import IP, TCP, UDP, ICMP

def scanner(target, startport, endport):
    print("Scanning "+ target +" for open TCP ports\n")

    # Incrementing the end port to allow us to scan only one port
    if startport == endport:
        endport += 1

    for port in range(startport,endport):
        packet = IP(dst=target) / TCP(dport=port, flags='S')   # send a SYN to initiate three-way handshake
        response = sr1(packet, timeout=0.5, verbose=0,iface='VirtualBox Host-Only Ethernet Adapter')    # send the packet to virtual machine
        if response is not None:
            if response.haslayer(TCP) and response.getlayer(TCP).flags == 0x12: #check for SYN-ACK response
                print('Port ' + str(port) + ' is open!')
            # Check ICMP Layer for filter error
            elif response.haslayer(ICMP) and int(response.getlayer(ICMP).type)==3 and int(response.getlayer(ICMP).code) in [1,2,9,10,13]: # Check the response for host denial
                print('Port ' + str(port) + ' is filtered!')
            else:
                print(response.getlayer(ICMP).code)
                print('Port ' + str(port) + ' is unreachable or response is host prohibited!')
            sr(IP(dst=target)/TCP(dport=response.sport, flags='R'),timeout=0.5,verbose=0)   # R = RST (Sending reset package to terminate connection)
        else:
            print('Port ' + str(port) + ' is closed!')

    print('Scanning complete!\n')