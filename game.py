# Imports
import sys

sys.path.append('src')

import socket, pygame, random, json

from Grid import Grid
from Snake import Snake
from Fruit import Fruit

from settings import MAP_SIZE

# Connect to server
from settings import SERVER_IP, SERVER_PORT
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, SERVER_PORT))

# Send PASSKEY
user_input = sys.stdin.readline().strip()
client.send(user_input.encode())
print(client.recv(1024).decode())

# "Now playing" message
print('Yow are now playing snake!')

# Initialize game
pygame.init()

# Screen setup
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_SIZE, FPS_VALUE
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption('Snake Game')

# Game fps setup
fps = pygame.time.Clock()

# Game entities
game_grid = Grid()
snake = Snake()

# Default snake movement
last_pressed_key = pygame.K_d

# User events
SECOND = 1000

MOVE_SNAKE = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_SNAKE, 1 * SECOND)

# SPAWN_FRUIT = pygame.USEREVENT + 2
# pygame.time.set_timer(SPAWN_FRUIT, 2 * SECOND)

SCORE = 0

fruits = []

def graceful_exit():
    client.shutdown(socket.SHUT_RDWR)
    client.close()
    pygame.quit()
    sys.exit()

import select


recv_buffer = ""
def receive_messages():
    global recv_buffer
    messages = []
    try:
        chunk = client.recv(1024).decode()
        if chunk == '':
            graceful_exit()  # disconnected
        recv_buffer += chunk
        while '\n' in recv_buffer:
            line, recv_buffer = recv_buffer.split('\n', 1)
            if line.strip():
                messages.append(json.loads(line))
    except BlockingIOError:
        pass  # no data ready
    return messages

from settings import WHITE, SNAKE, FRUIT, WALL, FPS_VALUE, FRUIT_POINTS, WIN_SCORE
while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            graceful_exit()

        # Capture valid input
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w or\
                event.key == pygame.K_a or\
                event.key == pygame.K_s or\
                event.key == pygame.K_d:

                last_pressed_key = event.key
                print(last_pressed_key)

        # Send valid input to server
        elif event.type == MOVE_SNAKE:
            client.sendall(f"{last_pressed_key}\n".encode())

    # TODO receive snake body and fruit list from server, update grid and render grid
    messages = receive_messages()
    for message in messages:
        if message['type'] == 'good':
            print('WIN!')
            graceful_exit()

        elif message['type'] == 'bad':
            print('LOSE')
            graceful_exit()

        elif message['type'] == 'update':
            snake.body = [tuple(coord) for coord in message['snake_body']]
            fruits = [tuple(coord) for coord in message['fruits']]
            SCORE = message['score']
            snake.draw_self(game_grid)

            for (r, c) in fruits:
                f = Fruit(r, c)
                f.draw_self(game_grid)

    game_grid.draw_self(screen)

    # TODO recv data from server

    # TODO client logic here
        # TODO send input here

    # TODO send data to server

    pygame.display.update()
    fps.tick(FPS_VALUE)

