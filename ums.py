import socket 
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.bind(('127.0.0.1',1234))
client={}

while True:
    msg,addr=s.recvfrom(1024)
    if addr not in client:
        name=msg.decode()
        client[addr]=name
        s.sendto("Connected".encode(),addr)
        continue
    name=client[addr]
    msg=msg.decode()
    if msg=='exit':
        print(name," left")
        del client[addr]
        continue
    print(name,": ",msg)
    for i in client:
        if i!=addr:
            s.sendto(f"{name}: {msg}".encode(),i)



    


