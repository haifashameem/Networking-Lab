import socket
import threading
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',12345))
s.listen()

def client_setup(conn,name):
    while True:
        msg=conn.recv(1024).decode()
        if msg=='exit':
            print(f"Client {name} has left")
            break
        print(f"{name}:{msg}")
        broadcast(conn,f"{name}:{msg}")
    conn.close()
    clients.remove((conn,name))
      


def broadcast(conn,msg):
    for i,j in clients:
        if i!=conn:
            i.sendall(msg.encode())

clients=[]
while True:
    conn,addr=s.accept()
    name=conn.recv(1024).decode()
    clients.append((conn,name))
    threading.Thread(
        target=client_setup,
        args=(conn,name),
        daemon=True
    ).start()