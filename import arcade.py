import arcade
import random

# 화면 설정
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Snake Game"

GRID_SIZE = 20
MOVE_SPEED = 0.15

class SnakeGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        arcade.set_background_color(arcade.color.BLACK)

        self.snake = [(300, 300)]
        self.direction = (GRID_SIZE, 0)

        self.food = self.spawn_food()

        self.timer = 0
        self.game_over = False
        self.score = 0

    def spawn_food(self):
        x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
        y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
        return (x, y)

    def on_draw(self):
        arcade.start_render()

        if self.game_over:
            arcade.draw_text(
                "GAME OVER",
                SCREEN_WIDTH / 2 - 120,
                SCREEN_HEIGHT / 2,
                arcade.color.RED,
                40
            )

            arcade.draw_text(
                f"Score: {self.score}",
                SCREEN_WIDTH / 2 - 60,
                SCREEN_HEIGHT / 2 - 60,
                arcade.color.WHITE,
                24
            )
            return

        # 먹이 그리기
        arcade.draw_rectangle_filled(
            self.food[0] + GRID_SIZE // 2,
            self.food[1] + GRID_SIZE // 2,
            GRID_SIZE,
            GRID_SIZE,
            arcade.color.RED
        )

        # 뱀 그리기
        for segment in self.snake:
            arcade.draw_rectangle_filled(
                segment[0] + GRID_SIZE // 2,
                segment[1] + GRID_SIZE // 2,
                GRID_SIZE,
                GRID_SIZE,
                arcade.color.GREEN
            )

        arcade.draw_text(
            f"Score: {self.score}",
            10,
            570,
            arcade.color.WHITE,
            18
        )

    def update(self, delta_time):
        if self.game_over:
            return

        self.timer += delta_time

        if self.timer < MOVE_SPEED:
            return

        self.timer = 0

        head_x, head_y = self.snake[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        # 벽 충돌
        if (
            new_head[0] < 0 or
            new_head[0] >= SCREEN_WIDTH or
            new_head[1] < 0 or
            new_head[1] >= SCREEN_HEIGHT
        ):
            self.game_over = True
            return

        # 자기 몸 충돌
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        # 먹이 먹기
        if new_head == self.food:
            self.score += 1
            self.food = self.spawn_food()
        else:
            self.snake.pop()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP and self.direction != (0, -GRID_SIZE):
            self.direction = (0, GRID_SIZE)

        elif key == arcade.key.DOWN and self.direction != (0, GRID_SIZE):
            self.direction = (0, -GRID_SIZE)

        elif key == arcade.key.LEFT and self.direction != (GRID_SIZE, 0):
            self.direction = (-GRID_SIZE, 0)

        elif key == arcade.key.RIGHT and self.direction != (-GRID_SIZE, 0):
            self.direction = (GRID_SIZE, 0)

def main():
    game = SnakeGame()
    arcade.run()

if __name__ == "__main__":
    main()