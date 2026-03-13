import socket
def gentxt(text):
    text=text.upper().replace('J','I').replace(' ','')
    i=0
    res=[]
    for ch in text:
        res.append(ch)
        if i+1<len(text) and text[i]==text[i+1]:
            res.append('X')
        i+=1
    if len(res)%2!=0:
        res.append('X')
    return ''.join(res)

    
def genkey(key):
    key=key.upper().replace('J','I')
    res=[]
    for ch in key+'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if ch not in res:
            res.append(ch)
    return res

    
def encrypt(a,b,key):
    r1,c1=divmod(key.index(a),5)
    r2,c2=divmod(key.index(b),5)
    if r1==r2:
        return key[r1*5+(c1+1)%5]+key[r2*5+(c2+1)%5]
    elif c1==c2:
        return key[((r1+1)%5)*5+c1]+key[((r2+1)%5)*5+c2]
    else:
        return key[r1*5+c2]+key[r2*5+c1]

    
def decrypt(a,b,key):
    r1,c1=divmod(key.index(a),5)
    r2,c2=divmod(key.index(b),5)
    if r1==r2:
        return key[r1*5+(c1-1)%5]+key[r2*5+(c2-1)%5]
    elif c1==c2:
        return key[((r1-1)%5)*5+c1]+key[((r2-1)%5)*5+c2]
    else:
        return key[r1*5+c2]+key[r2*5+c1]
    
def playfair(mode,text,key):
    ntext=gentxt(text)
    print(f"generated text{ntext}")
    nkey=genkey(key)
    print(nkey)
    res=''
    for i in range(0,len(ntext)-1,2):
        a=ntext[i]
        b=ntext[i+1]
        if mode=='e':
            res+=encrypt(a,b,nkey)
        elif mode=='d':
            res+=decrypt(a,b,nkey)
        else:
            print("invalid")
    return res



    
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',12345))
s.listen(1)
conn,addr=s.accept()
while True:
    data=conn.recv(1024).decode()
    mode,text,key=data.split(',')
    if text=='bye':
        break
    res=playfair(mode,text,key)
    conn.send(res.encode())
conn.close()
s.close()