import socket
import threading
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
c=('127.0.0.1',1234)

name=input("namee: ")
s.sendto(name.encode(),c)

def rcv():
    while True:
        try:
            msg,addr=s.recvfrom(1024)
            print(msg.decode())
        except:
            break
threading.Thread(target=rcv, daemon=True).start()

while True:
    msg=input()
    s.sendto(msg.encode(),c)
    if msg=='exit':
        break

