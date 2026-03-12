import socket
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',12345))
s.listen(1)

conn, addr=s.accept()
print("connected",addr)
while True:
    data=conn.recv(1024)
    if not data:
        break
    print("Client:"+data.decode())
    msg=input("Server:")
    conn.send(msg.encode())
conn.close()