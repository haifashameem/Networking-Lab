import socket
import threading
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',1234))
s.listen()
balance={"haifa":1000000,
         "henry":10000,
         "bunny":2000}
client=[]
def client_setup(name,conn):
    while True:
        msg=conn.recv(1024).decode()
        if msg=='exit':
            break
        if msg=='balance':
            bal=str(balance.get(name,"no entry"))
            conn.send(bal.encode())
        elif 'deposit' in msg:
            d,dep=msg.split(',')
            balance[name]+=int(dep)
            bal=balance.get(name,"no entry")
            conn.send(f"balance: {bal}".encode())
        elif 'withdraw' in msg:
            w,wit=msg.split(',')
            balance[name]-=int(wit)
            bal=balance.get(name,"no entry")
            conn.send(f"balance: {bal}".encode())
        else:
            print(name+":"+msg)
            broadcast(conn,f"{name}: {msg}")
    conn.close()
    print(name+" left")
    client.remove((name,conn))


def broadcast(conn,msg):
    for i,j in client:
        if j!=conn:
            j.sendall(msg.encode())

while True:
    conn,addr=s.accept()
    name=conn.recv(1024).decode()
    client.append((name,conn))
    conn.send("Connected".encode())
    print(f"{name} joined")
    threading.Thread(
        target=client_setup,
        args=(name,conn),
        daemon=True
    ).start()


