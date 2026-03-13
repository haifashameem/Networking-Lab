import socket

def lzw_encrypt(text):
    dict={chr(i):str(i) for i in range(256)}
    w=''
    res=[]
    size=256
    for c in text:
        wc=w+c
        if wc in dict:
            w=wc
        else:
            res.append(dict[w])
            dict[wc]=str(size)
            size+=1
            w=c
    if w:
        res.append(dict[w])
    return ' '.join(res)

def lzw_decrypt(code):
    dict={i:chr(i) for i in range(256)}
    code=list(map(int,code.split()))
    w=chr(code[0])
    res=[w]
    size=256
    for k in code[1:]:
        if k in dict:
            entry=dict[k]
        else:
            entry=w+w[0]
        res.append(entry)
        dict[size]=w+entry[0]
        size+=1
        w=entry
    return ''.join(res)



s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(('127.0.0.1',12345))
s.listen(1)
conn,addr=s.accept()
while True:
    data=conn.recv(1024).decode()
    mode,text=data.split(',')
    if text=='bye':
        break
    if mode=='e':
        res=lzw_encrypt(text)
    else:
        res=lzw_decrypt(text)
    conn.send(res.encode())
conn.close()
s.close()