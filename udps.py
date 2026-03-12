import socket
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.bind(('127.0.0.1',12345))

data_w={
    "Kerala":"Sunny",
    "TN":"Moody"
}
while True:
    city,addr=s.recvfrom(1024)
    if city.decode()=='bye':
        break
    w=data_w.get(city.decode(),"not found")
    s.sendto(w.encode(),addr)
s.close()
