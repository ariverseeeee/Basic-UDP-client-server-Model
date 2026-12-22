import socket

host, port = "127.0.0.1", 5000

serversocket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

serversocket.bind((host, port))
serversocket.listen()

print("Server is listening")

clientsocket, clientaddress = serversocket.accept()

print("Client Connected: ", clientaddress)

data = clientsocket.recv(1024)

message = data.decode("utf-8")

print("client Message: ", message)

response = "Server is alive"

clientsocket.sendall(response.encode("utf-8"))

clientsocket.close()
serversocket.close()
