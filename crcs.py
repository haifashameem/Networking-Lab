import socket
def xorfn(a,b):
    res=''
    for i in range(1,len(b)):
        if a[i]==b[i]:
            res+='0'
        else:
            res+='1'
    return res
def mod2(div,d):
    p=len(d)
    tmp=div[:p]
    while p<len(div):
        if tmp[0]=='1':
            tmp=xorfn(d,tmp)+div[p]
        else:
            tmp=xorfn('0'*len(d),tmp)+div[p]
        p+=1
    if tmp[0]=='1':
        tmp=xorfn(d,tmp)
    else:
        tmp=xorfn('0'*len(d),tmp)
    return tmp

key='1011'
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',12345))
s.listen(1)
conn,addr=s.accept()
code=conn.recv(1024).decode()
if mod2(code,key)=='0'*(len(key)-1):
    print("No error")
    res="No err"
else:
    print("error detected")
    res="err"
print(res)
conn.send(res.encode())


