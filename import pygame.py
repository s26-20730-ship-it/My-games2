import pygame
import random

# 초기화
pygame.init()

# 화면 크기
WIDTH = 300
HEIGHT = 600
BLOCK_SIZE = 30

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")

CLOCK = pygame.time.Clock()

# 색상
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
WHITE = (255, 255, 255)

COLORS = [
    (0, 255, 255),
    (0, 0, 255),
    (255, 165, 0),
    (255, 255, 0),
    (0, 255, 0),
    (128, 0, 128),
    (255, 0, 0)
]

# 테트리스 블록 모양
SHAPES = [
    [[1, 1, 1, 1]],

    [[1, 0, 0],
     [1, 1, 1]],

    [[0, 0, 1],
     [1, 1, 1]],

    [[1, 1],
     [1, 1]],

    [[0, 1, 1],
     [1, 1, 0]],

    [[0, 1, 0],
     [1, 1, 1]],

    [[1, 1, 0],
     [0, 1, 1]]
]

GRID_WIDTH = WIDTH // BLOCK_SIZE
GRID_HEIGHT = HEIGHT // BLOCK_SIZE

# 게임 보드
grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

class Piece:
    def __init__(self):
        self.shape = random.choice(SHAPES)
        self.color = random.choice(COLORS)
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

def draw_grid():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            pygame.draw.rect(
                SCREEN,
                grid[y][x],
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            )

            pygame.draw.rect(
                SCREEN,
                GRAY,
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE),
                1
            )

def draw_piece(piece):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                pygame.draw.rect(
                    SCREEN,
                    piece.color,
                    (
                        (piece.x + x) * BLOCK_SIZE,
                        (piece.y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                )

def valid_move(piece, dx, dy):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                new_x = piece.x + x + dx
                new_y = piece.y + y + dy

                if (
                    new_x < 0 or
                    new_x >= GRID_WIDTH or
                    new_y >= GRID_HEIGHT
                ):
                    return False

                if new_y >= 0 and grid[new_y][new_x] != BLACK:
                    return False

    return True

def merge_piece(piece):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                grid[piece.y + y][piece.x + x] = piece.color

def clear_lines():
    global grid

    new_grid = [row for row in grid if BLACK in row]

    cleared = GRID_HEIGHT - len(new_grid)

    for _ in range(cleared):
        new_grid.insert(0, [BLACK for _ in range(GRID_WIDTH)])

    grid = new_grid

def rotate(piece):
    rotated = list(zip(*piece.shape[::-1]))
    rotated = [list(row) for row in rotated]

    old_shape = piece.shape
    piece.shape = rotated

    if not valid_move(piece, 0, 0):
        piece.shape = old_shape

piece = Piece()

fall_time = 0
running = True

while running:
    SCREEN.fill(BLACK)

    fall_time += CLOCK.get_rawtime()
    CLOCK.tick()

    if fall_time > 500:
        fall_time = 0

        if valid_move(piece, 0, 1):
            piece.y += 1
        else:
            merge_piece(piece)
            clear_lines()
            piece = Piece()

            if not valid_move(piece, 0, 0):
                running = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                if valid_move(piece, -1, 0):
                    piece.x -= 1

            elif event.key == pygame.K_RIGHT:
                if valid_move(piece, 1, 0):
                    piece.x += 1

            elif event.key == pygame.K_DOWN:
                if valid_move(piece, 0, 1):
                    piece.y += 1

            elif event.key == pygame.K_UP:
                rotate(piece)

    draw_grid()
    draw_piece(piece)

    pygame.display.update()

pygame.quit()