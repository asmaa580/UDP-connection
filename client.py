import socket
import time

client =socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
client.settimeout(1)

packet_number=0

while True:
    client.sendto(str(packet_number).encode('UTF-8'),('127.0.0.1','5005'))
    print ("The requested packet is")
    print (packet_number)
    
