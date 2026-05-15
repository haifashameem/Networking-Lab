import socket
import threading
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect(('127.0.0.1',1234))
name=input()
s.send(name.encode())
def rcv():
    while True:
        msg=s.recv(1204).decode()
        if msg:
            print(msg)
        else:
            break
threading.Thread(target=rcv, daemon=True).start()
while True:
    msg=input()
    s.send(msg.encode())
    if msg=='exit':
        break


