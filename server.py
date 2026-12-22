import socket

host, port = "127.0.0.1", 5000

serversocket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

serversocket.bind((host, port))

print("Server is listening")

clientsocket, clientaddress = serversocket.recvfrom(1024)

message = data.decode("utf-8")

print("client Address: ", clientaddress)
print("Client message: ", message)

response = "Message received!"

serversocket.sendato(response.encode("utf-8"))

serversocket.close()
