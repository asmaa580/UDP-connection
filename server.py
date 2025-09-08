import socket

server =socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
server.bind('127.0.0.1','5005')

message,address=server.recvfrom(1024)
packet_number=int(message.decode('UTF-8'))
packet_data=f"packet {packet_number}"


