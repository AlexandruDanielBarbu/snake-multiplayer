# Imports
import sys

sys.path.append('src')

import socket, pygame, random

from Grid import Grid
from Snake import Snake
from Fruit import Fruit

from settings import MAP_SIZE

# TODO Connect to server
from settings import SERVER_IP, SERVER_PORT
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_IP, SERVER_PORT))

# TODO Send PASSKEY
user_input = sys.stdin.readline().strip()
client.send(user_input.encode())
print(client.recv(1024).decode())

# TODO "Now playing" message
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
snake.draw_self(game_grid)

# Default snake movement
move_directions = {
    'up':    (-1, 0),
    'down':  (1, 0),
    'left':  (0, -1),
    'right': (0, 1)
}

snake_move_dir = move_directions['right']
last_pressed_key = pygame.K_d

# User event
SECOND = 1000

MOVE_SNAKE = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_SNAKE, 1 * SECOND)

SPAWN_FRUIT = pygame.USEREVENT + 2
pygame.time.set_timer(SPAWN_FRUIT, 2 * SECOND)

SCORE = 0

fruits = []

from settings import WHITE, SNAKE, FRUIT, WALL, FPS_VALUE, FRUIT_POINTS, WIN_SCORE
while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            # TODO close connection
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w or\
                event.key == pygame.K_a or\
                event.key == pygame.K_s or\
                event.key == pygame.K_d:

                last_pressed_key = event.key
                print(last_pressed_key)

        elif event.type == MOVE_SNAKE:
            if last_pressed_key == pygame.K_w:
                snake_move_dir = move_directions['up']
            elif last_pressed_key == pygame.K_s:
                snake_move_dir = move_directions['down']
            elif last_pressed_key == pygame.K_a:
                snake_move_dir = move_directions['left']
            elif last_pressed_key == pygame.K_d:
                snake_move_dir = move_directions['right']

            # print(f'last pressed key was {last_pressed_key}')
            # dr = [key for key, val in move_directions.items() if val == snake_move_dir]
            # print(f'Snake moving {dr}')

            last_body_part = snake.move(snake_move_dir, game_grid.grid)

            if snake.check_collisions(game_grid.grid):
                print('GAME OVER')
                sys.exit()

            for fruit in fruits:
                if snake.check_fruit_collisiion(fruit):
                    snake.grow(last_body_part)
                    SCORE += FRUIT_POINTS

                    if SCORE >= WIN_SCORE:
                        print('YOU WIN!')
                        sys.exit()

            snake.draw_self(game_grid)

        elif event.type == SPAWN_FRUIT:

            available_pos =[]
            for i in range(1, MAP_SIZE):
                for j in range(1, MAP_SIZE):
                    if game_grid.grid[i][j] == ' ':
                        available_pos.append((i, j))

            fruit_coords = (fruit_row, fruit_col) = random.choice(available_pos)

            fruit = Fruit(fruit_row, fruit_col)
            fruits.append(fruit_coords)
            fruit.draw_self(game_grid)
    game_grid.draw_self(screen)
    # TODO recv data from server

    # TODO client logic here
        # TODO send input here

    # TODO send data to server

    pygame.display.update()
    fps.tick(FPS_VALUE)

