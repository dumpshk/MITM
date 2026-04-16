import socket
p=23
g=5
x=6
y=(g**x)%p
receiver=socket.socket()
receiver.bind(("localhost",7001))
receiver.listen(1)
conn,addr=receiver.accept()
data=conn.recv(1024).decode()
c1,c2=data.split("|")
c1=int(c1)
c2=int(c2)
print("Receiver ciphertext: ",(c1,c2))
s=(c1**x)%p
for i in range(1,p):
    if(s*i)%p==1:
        s_inv=i
        break
m=(c2*s_inv)%p
print("Decrypted message: ",m)
conn.close()
receiver.close()

