# Imports
import sys

sys.path.append('src')

import socket

# from settings import SERVER_IP, SERVER_PORT
# client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# client.connect((SERVER_IP, SERVER_PORT))


while True:
    # TODO recv data from server

    # TODO client logic here
        # TODO send input here

    # TODO send data to server


    user_input = sys.stdin.readline().strip()

    client.send(user_input.encode())

    print(client.recv(1024).decode())
