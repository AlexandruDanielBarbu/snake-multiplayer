# Imports
import sys
sys.path.append('src')

import socket, select
from enum import Enum

# Server status codes
class ServerStatus(Enum):
    RUNNING = 1
    QUIT = 2
    PAUSE = 3

SERVER_STATUS = ServerStatus.RUNNING.value

SERVER_COMMANDS = [
    '.exit',  # Used for exit
    '.map'    # Used to display the internal map the server has of the game
]

# Setup server
from settings import SERVER_IP, SERVER_PORT, MAX_CONNECTIONS
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((SERVER_IP, SERVER_PORT))
server_socket.listen(MAX_CONNECTIONS)

# File descriptors to monitor
inputs = [
    server_socket,
    sys.stdin
]

from settings import PASSKEY
print(f'Server is listening on {SERVER_IP}:{SERVER_PORT}')

while SERVER_STATUS == ServerStatus.RUNNING.value:
    readable, writable, exceptional = select.select(inputs, [], [])

    for fd in readable:
        # Handle new connection
        if fd is server_socket:
            client_socket, client_address = server_socket.accept()

            print(f'Accepting connection from {client_address}')

            passkey = client_socket.recv(1024).decode()

            if passkey == PASSKEY:
                inputs.append(client_socket)
                client_socket.send('Hello and welcome!'.encode())

            else:
                client_socket.send('Connection denied! Incorrect passkey!'.encode())
                client_socket.close()

        # Server commands
        elif fd is sys.stdin:
            user_input = sys.stdin.readline().strip()

            if user_input == SERVER_COMMANDS[0]:
                for sock in inputs:
                    sock.close()
                inputs.clear()
                SERVER_STATUS = ServerStatus.QUIT.value
                break

        # Data from a client
        else:
            print(fd.recv(1024).decode())
            fd.send('Hello from server'.encode())

            # TODO accept client data
            # TODO server logic
            # TODO send data to client



