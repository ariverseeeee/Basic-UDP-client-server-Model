import socket

# Defined host and port
host, port = "127.0.0.1", 5000

clientsocket = socket.socket(
  socket.AF_INET,
  socket.SOCK_STREAM
)

try:
  clientsocket.connect((host, port))
  message = input("Enter your message: ")
  clientsocket.sendall(message.encode("utf-8"))
  response = clientsocket.recv(1024)
  print("Server Message: ", response.decode("utf-8"))

except ConnectionRefusedError:
  print("Unable to connect! Please check server status")

except:
  print("Unknown error occured!")
