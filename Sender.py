import socket
p=23
g=5
y=4
m=int(input("Enter the message to be sent: "))
k=3
c1=(g**k)%p
c2=(m*(y**k))%p
sender=socket.socket()
print("Message to be sent: ",m)
print("Ciphertext to be sent: ",(c1,c2))
sender.connect(("localhost",7000))
data=str(c1)+"|"+str(c2)
sender.send(data.encode())
sender.close()

