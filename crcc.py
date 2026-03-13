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

def encrypt(code,key):
    codeword=code+'0'*(len(key)-1)
    r=mod2(codeword,key)
    codeword=code+str(r)
    return codeword

def intr_error(code):
    pos=int(input("pos? "))
    if code[pos]=='0':
        codeword=code[:pos]+'1'+code[pos+1:]
    else:
        codeword=code[:pos]+'0'+code[pos+1:]
    return codeword

s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect(('127.0.0.1',12345))
key='1011'
data=input("Enter: ")
f=input("error(y/n) ")
code=encrypt(data,key)
if f=='y':
    code=intr_error(code)
s.send(code.encode())
res=s.recv(1024).decode()
print(res)

