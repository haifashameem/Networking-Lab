import socket
import threading
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect(('127.0.0.1',12345))

def receive():
    msg=s.recv(1024).decode()
    print(msg)

threading.Thread(target=receive,daemon=True).start()
name=input("enter name:")
s.send(name.encode())
while True:
    data=input()
    s.send(data.encode())
