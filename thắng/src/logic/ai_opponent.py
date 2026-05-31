import random
from src.settings import Move

def get_ai_move() -> Move:
    """Trả về một nước đi ngẫu nhiên cho AI."""
    # Chỉ chọn Búa, Bao hoặc Kéo, bỏ qua NONE
    valid_moves = [Move.ROCK, Move.PAPER, Move.SCISSORS]
    return random.choice(valid_moves)