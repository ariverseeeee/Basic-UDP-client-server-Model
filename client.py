import socket

host = "127.0.0.1"
port = 5000

clientsocket = socket.socket(
  socket.AF_INET,
  socket.SOCK_DGRAM
)

try:
  message = input("Enter your message: ")
  clientsocket.sendto(message.encode("utf-8"), (host, port))
  clientsocket, clientaddress = clientsocket.recvfrom(1024)
  print("Server Message: ", response.decode("utf-8"))

except OSError:
  print("Error occured!")
