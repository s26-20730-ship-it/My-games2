import pygame
import random

# 초기화
pygame.init()

# 화면 설정
WIDTH = 600
HEIGHT = 600
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# 색상
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# 폰트
font = pygame.font.SysFont("arial", 30)

# 뱀 초기값
snake = [(300, 300)]
dx = BLOCK
dy = 0

# 먹이 생성
food_x = random.randrange(0, WIDTH, BLOCK)
food_y = random.randrange(0, HEIGHT, BLOCK)

score = 0
running = True
game_over = False

while running:

    clock.tick(10)

    # 이벤트 처리
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and dy == 0:
                dx = 0
                dy = -BLOCK

            elif event.key == pygame.K_DOWN and dy == 0:
                dx = 0
                dy = BLOCK

            elif event.key == pygame.K_LEFT and dx == 0:
                dx = -BLOCK
                dy = 0

            elif event.key == pygame.K_RIGHT and dx == 0:
                dx = BLOCK
                dy = 0

    if not game_over:

        # 머리 이동
        head_x = snake[0][0] + dx
        head_y = snake[0][1] + dy

        new_head = (head_x, head_y)

        # 벽 충돌
        if (
            head_x < 0 or
            head_x >= WIDTH or
            head_y < 0 or
            head_y >= HEIGHT
        ):
            game_over = True

        # 몸 충돌
        if new_head in snake:
            game_over = True

        snake.insert(0, new_head)

        # 먹이 먹기
        if head_x == food_x and head_y == food_y:

            score += 1

            food_x = random.randrange(0, WIDTH, BLOCK)
            food_y = random.randrange(0, HEIGHT, BLOCK)

        else:
            snake.pop()

    # 화면 그리기
    screen.fill(BLACK)

    # 먹이
    pygame.draw.rect(
        screen,
        RED,
        (food_x, food_y, BLOCK, BLOCK)
    )

    # 뱀
    for segment in snake:
        pygame.draw.rect(
            screen,
            GREEN,
            (segment[0], segment[1], BLOCK, BLOCK)
        )

    # 점수
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # 게임 오버
    if game_over:
        over_text = font.render("GAME OVER", True, RED)
        screen.blit(over_text, (200, 280))

    pygame.display.update()

pygame.quit()