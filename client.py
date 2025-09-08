import socket
import time

client =socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
client.settimeout(1)