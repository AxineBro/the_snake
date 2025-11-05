from random import randint

import pygame


SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

BOARD_BACKGROUND_COLOR = (0, 0, 0)

BORDER_COLOR = (93, 216, 228)

APPLE_COLOR = (255, 0, 0)

SNAKE_COLOR = (0, 255, 0)

SPEED = 20

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

pygame.display.set_caption('Змейка')

clock = pygame.time.Clock()


class GameObject:
    """
    This is the base class from which other game
    objects are inherited. It contains the common
    attributes of game objects
    """

    def __init__(self) -> None:
        self.position = (GRID_WIDTH // 2 * GRID_SIZE, GRID_HEIGHT // 2
                         * GRID_SIZE)
        self.body_color = SNAKE_COLOR

    def draw(self):
        """
        An abstract method that is intended to
        be overridden in child classes
        """
        pass


class Apple(GameObject):
    """
    A class inherited from GameObject
    that describes an apple and its actions
    """

    def __init__(self) -> None:
        super().__init__()
        self.randomize_position()
        self.body_color = APPLE_COLOR

    def randomize_position(self) -> None:
        """
        Sets the random position of the apple on the game
        board — sets the position attribute to a new value
        """
        self.position = (
            randint(0, GRID_WIDTH - 1) * GRID_SIZE,
            randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        )

    def draw(self) -> None:
        """Draws an apple on the game surface"""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """
    A class inherited from GameObject
    that describes a snake and its behavior
    """

    def __init__(self) -> None:
        self.positions = [(GRID_WIDTH // 2 * GRID_SIZE, GRID_HEIGHT // 2
                           * GRID_SIZE)]
        self.direction = RIGHT
        self.reset()
        super().__init__()

    def reset(self) -> None:
        """Resets the snake to its initial state"""
        self.length = 1
        self.positions = [self.get_head_position()]
        self.next_direction = None
        self.body_color = SNAKE_COLOR
        self.last = self.positions[-1]

    def update_direction(self) -> None:
        """Updates the snake's movement direction"""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self) -> None:
        """
        Updates the snake's position (coordinates of each section) by
        adding a new head to the beginning of the positions list and
        removing the last element if the snake's length has not increased
        """
        position_x, position_y = self.positions[0]

        self.last = self.positions[-1]

        direction_x, direction_y = self.direction
        next_position_x = position_x + direction_x * GRID_SIZE
        next_position_y = position_y + direction_y * GRID_SIZE

        if next_position_x < 0:
            next_position_x = SCREEN_WIDTH - GRID_SIZE
        elif next_position_x >= SCREEN_WIDTH:
            next_position_x = 0
        if next_position_y < 0:
            next_position_y = SCREEN_HEIGHT - GRID_SIZE
        elif next_position_y >= SCREEN_HEIGHT:
            next_position_y = 0

        self.positions.insert(0, (next_position_x, next_position_y))

        if len(self.positions) > self.length:
            self.positions.pop()

    def draw(self):
        """Draws a snake on the screen, erasing the trail"""
        for position in self.positions[:-1]:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)

        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def get_head_position(self) -> tuple:
        """Returns the position of the snake's head"""
        return self.positions[0]


def handle_keys(game_object):
    """Processes key presses to change the snake's direction"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """
    The object states are updated: the snake
    handles key presses and moves according to
    the selected direction
    """
    pygame.init()

    snake = Snake()
    apple = Apple()
    while True:
        clock.tick(SPEED)

        handle_keys(snake)
        snake.update_direction()
        snake.move()
        if snake.get_head_position() == apple.position:
            snake.length += 1
            while True:
                apple.randomize_position()
                if apple.position not in snake.positions[1:]:
                    break

        if snake.get_head_position() in snake.positions[1:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)

        snake.draw()
        apple.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
