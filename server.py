import socket
import random
import threading

server =socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
server.bind('127.0.0.1','5005')
def send_data(): 
    while True:
        message,address=server.recvfrom(1024)
        packet_number=int(message.decode('UTF-8'))
        packet_data=f"packet {packet_number}"

        send =random.choice([True,False])

        if send:
            server.sendto(packet_data.encode('UTF-8'),address)
            print(packet_data)
            print("is send")
        else :
            print ("Data is loss")


thread = threading.Thread(target=send_data)
thread.start() 
 


