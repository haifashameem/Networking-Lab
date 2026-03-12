import socket
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
c=('127.0.0.1',12345)

while True:
    city=input("nter city: ")
    s.sendto(city.encode(),c)
    w,addr=s.recvfrom(1024)
    print("weather: "+w.decode())

