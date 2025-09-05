# Imports
import sys
sys.path.append('src')

import socket, select, time, json, pygame, random
from enum import Enum
from Grid import Grid, wall_list
from Snake import Snake
from Fruit import Fruit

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

game_map = Grid()
snake = Snake()
fruits = []

last_time = time.perf_counter()

move_directions = {
    'up':    (-1, 0),
    'down':  (1, 0),
    'left':  (0, -1),
    'right': (0, 1)
}

snake_move_dir = move_directions['right']

SCORE = 0

spawn_fruit_timer_max = 2
spawn_fruit_timer = 0
move_snake_max = 1
move_snake = 0

from settings import PASSKEY, FRUIT_POINTS, WIN_SCORE, MAP_SIZE
print(f'Server is listening on {SERVER_IP}:{SERVER_PORT}')

TARGET_FPS = 30
FRAME_DURATION = 1 / TARGET_FPS

while SERVER_STATUS == ServerStatus.RUNNING.value:
    current_time = time.perf_counter()
    delta_time = current_time - last_time
    last_time = current_time

    # Timers
    spawn_fruit_timer += delta_time
    move_snake += delta_time

    readable, _, _ = select.select(inputs, [], [], 0)

    for fd in readable:
        # Handle new connection
        if fd is server_socket:
            client_socket, client_address = server_socket.accept()

            print(f'Accepting connection from {client_address}')

            passkey = client_socket.recv(1024).decode()

            if passkey == PASSKEY:
                client_socket.setblocking(False)
                inputs.append(client_socket)
                client_socket.sendall(b'Hello and welcome!\n')
            else:
                client_socket.sendall(b'Connection denied! Incorrect passkey!\n')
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
            try:
                # read data from client
                data = fd.recv(1024).decode()

                if data == '':  # disconnected
                    inputs.remove(fd)
                    fd.close()
                    continue

                data = int(data.strip())

                # Compute snake move direction
                if data == pygame.K_w: snake_move_dir = move_directions['up']
                elif data == pygame.K_s: snake_move_dir = move_directions['down']
                elif data == pygame.K_a: snake_move_dir = move_directions['left']
                elif data == pygame.K_d: snake_move_dir = move_directions['right']

            except BlockingIOError:
                pass

            except ValueError:
                print("Received invalid integer from client")

    # Spawn new fruit if necessary
    if spawn_fruit_timer >= spawn_fruit_timer_max:
        spawn_fruit_timer = 0

        occupied_pos = wall_list + snake.body + fruits
        available_pos = []

        for i in range(1, MAP_SIZE):
            for j in range(1, MAP_SIZE):
                if (i, j) not in occupied_pos:
                    available_pos.append((i, j))

        fruit_coords = (fruit_row, fruit_col) = random.choice(available_pos)

        fruits.append(fruit_coords)

    if move_snake >= move_snake_max:
        move_snake = 0

        # Move snake
        last_body_part = snake.move(snake_move_dir, game_map.grid)

        # Check if game over bad
        if snake.check_collisions(game_map.grid):
            print('GAME OVER')
            game_state = {
                'type': 'bad',
            }

            for client_fd in inputs:
                if client_fd not in (server_socket, sys.stdin):
                    try:
                        client_fd.sendall((json.dumps(game_state) + '\n').encode())
                    except BlockingIOError:
                        pass

            sys.exit()

        # check if collision with fruit or good game over
        for i in range(0, len(fruits)):
            if snake.check_fruit_collisiion(fruits[i]):
                snake.grow(last_body_part)
                SCORE += FRUIT_POINTS

                if SCORE >= WIN_SCORE:
                    print('YOU WIN!')
                    game_state = {
                        'type': 'good',
                    }

                    for client_fd in inputs:
                        if client_fd not in (server_socket, sys.stdin):
                            try:
                                client_fd.sendall((json.dumps(game_state) + '\n').encode())
                            except BlockingIOError:
                                pass

                    sys.exit()

                # Delete this fruit from the list
                fruits.pop(i)

        # Send data back
        game_state = {
            'type': 'update',
            'snake_body': snake.body,
            'fruits': fruits,
            'score': SCORE
        }

        for client_fd in inputs:
            if client_fd not in (server_socket, sys.stdin):
                try:
                    client_fd.sendall((json.dumps(game_state) + '\n').encode())
                except BlockingIOError:
                    pass

    # Sleep to maintain ~30 FPS
    elapsed = time.perf_counter() - current_time
    if elapsed < FRAME_DURATION:
        time.sleep(FRAME_DURATION - elapsed)
