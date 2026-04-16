import socket
p=23
g=5
x_a=4
y_a=(g**x_a)%p
y_real=8
receiver=socket.socket()
receiver.bind(("localhost",7000))
receiver.listen(1)
conn,addr=receiver.accept()
data=conn.recv(1024).decode()
c1,c2=data.split("|")
c1=int(c1)
c2=int(c2)
print("Receiver ciphertext: ",(c1,c2))
s=(c1**x_a)%p
for i in range(1,p):
    if(s*i)%p==1:
        s_inv=i
        break
m=(c2*s_inv)%p
print("Attacker reads message: ",m)
k=3
c1_new=(g**k)%p
c2_new=(m*(y_real**k))%p
sender=socket.socket()
sender.connect(("localhost",7001))
data=str(c1_new)+"|"+str(c2_new)
sender.send(data.encode())
sender.close()
conn.close()
receiver.close()

