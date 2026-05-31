from enum import Enum

# Display Settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60
TITLE = "RPS: Tactical Showdown"

# Colors (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK_GRAY = (40, 40, 40)
ACCENT_COLOR = (200, 50, 50)

# Game Enums
class Move(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3
    NONE = 4 # For when a move hasn't been selected yet

class GameResult(Enum):
    WIN = 1
    LOSS = 2
    TIE = 3