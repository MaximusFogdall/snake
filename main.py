from SnakeSection import SnakeSection
import pygame
import random

pygame.init()
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

BLACK = (0, 0, 0)
GREEN = (110, 230, 92)
RED = (245, 102, 66)
cell_size = 10

MOVE = pygame.event.custom_type()
move_event = pygame.event.Event(MOVE)

def start():
    global dir
    global new_dir
    global SNAKE
    global apple_pos
    global sprint
    global score

    dir = 1
    new_dir = dir
    section = SnakeSection(4, dir, [10, 29])
    apple_pos = [30, 29]
    SNAKE = [section]
    pygame.time.set_timer(MOVE, 100)
    sprint = False
    score = 0

start()

while running:
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        new_dir = 1
    if keys[pygame.K_UP]:
        new_dir = 2
    if keys[pygame.K_LEFT]:
        new_dir = 3
    if keys[pygame.K_DOWN]:
        new_dir = 4
    if keys[pygame.K_LSHIFT]:
        if not sprint:
            sprint = True
            pygame.time.set_timer(MOVE, 20)
    else:
        if sprint:
            sprint = False
            pygame.time.set_timer(MOVE, 100)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == MOVE:
            if new_dir != dir and abs(dir - new_dir) != 2:
                SNAKE[-1].length -= 1
                head_pos = SNAKE[-1].GetHead()
                
                new_section = SnakeSection(1, new_dir, head_pos)
                SNAKE.append(new_section)

                dir = new_dir

            SNAKE[-1].MoveHead()
            SNAKE[0].MoveTail()
            if SNAKE[0].length == 0:
                SNAKE.pop(0)        

    head_pos = SNAKE[-1].GetHead()
    if dir == 1:
        head_pos[0] -= 1
    if dir == 2:
        head_pos[1] += 1
    if dir == 3:
        head_pos[0] += 1
    if dir == 4:
        head_pos[1] -= 1

    if apple_pos[0] == head_pos[0] and apple_pos[1] == head_pos[1]:
        apple_pos[0] = random.randrange(0, int(WIDTH / cell_size))
        apple_pos[1] = random.randrange(0, int(WIDTH / cell_size))
        SNAKE[0].Grow()
        score += 1

    pygame.display.set_caption(f"Snake (Score: {score})")

    if (0 > head_pos[0] or head_pos[0] >= int(WIDTH / cell_size)) or (0 > head_pos[1] or head_pos[1] >= int(HEIGHT / cell_size)):
        start()
    
    screen.fill(BLACK)

    for s in SNAKE:
        x = s.start[0] * cell_size
        y = s.start[1] * cell_size
        length = s.length * cell_size

        if s.direction == 1:
            if head_pos[1] == s.start[1] and (s.start[0] <= head_pos[0] and head_pos[0] < s.GetHead()[0]) and s != SNAKE[-1]:
                start()

            new_rect = pygame.Rect(x, y, length, cell_size)
            pygame.draw.rect(screen, GREEN, new_rect)

        if s.direction == 4:
            if head_pos[0] == s.start[0] and (s.start[1] <= head_pos[1] and head_pos[1] < s.GetHead()[1]) and s != SNAKE[-1]:
                start()

            new_rect = pygame.Rect(x, y, cell_size, length)
            pygame.draw.rect(screen, GREEN, new_rect)

        if s.direction == 3:
            if head_pos[1] == s.start[1] and (s.start[0] >= head_pos[0] and head_pos[0] > s.GetHead()[0]) and s != SNAKE[-1]:
                start()

            new_rect = pygame.Rect(x - length + cell_size, y, length, cell_size)
            pygame.draw.rect(screen, GREEN, new_rect)

        if s.direction == 2:
            if head_pos[0] == s.start[0] and (s.start[1] >= head_pos[1] and head_pos[1] > s.GetHead()[1]) and s != SNAKE[-1]:
                start()

            new_rect = pygame.Rect(x, y - length + cell_size, cell_size, length)
            pygame.draw.rect(screen, GREEN, new_rect)

        apple = pygame.Rect(apple_pos[0] * cell_size, apple_pos[1] * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, RED, apple)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()