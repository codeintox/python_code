import socket

#Create a socket object
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Define host and port to establish connection
host = '127.0.0.1'
port = 8085

#connect to the server
client_socket.connect((host,port))

#Send a message to the server
message = "hello"
client_socket.send(message.encode('utf-8'))

#Receive data from the server
data = client_socket.recv(1024).decode('utf-8')
print('Received from server : {data}')

#close the socket
client_socket.close()