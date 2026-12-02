import socket

#create a socket object
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Define host & port
host = '127.0.0.1'
port = 8085

#Bind the socket to the address
server_socket.bind((host,port))

#Start listening incoming connection
server_socket.listen(5)

print(f'Server listening on {host}:{port}...')

#Accept a connection and get the client socket
client_socket, client_adress = server_socket.accept()
print(f'Connection established with {client_adress}')

#Receive data from client side
data = client_socket.recv(1024).decode('utf-8')
print(f'Received : {data}')
