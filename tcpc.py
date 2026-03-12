import socket
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect(('127.0.0.1',12345))
print("Connected")
while True:
    msg=input("Client:")
    s.send(msg.encode())
    data=s.recv(1024)
    if not data:
        break
    print("Server:"+data.decode())
s.close()

