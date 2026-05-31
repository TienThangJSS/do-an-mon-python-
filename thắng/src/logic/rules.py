from src.settings import Move, GameResult

def resolve_match(player_move: Move, ai_move: Move) -> GameResult:
    """
    Xác định kết quả trận đấu dựa trên nước đi của người chơi và AI.
    """
    if player_move == Move.NONE or ai_move == Move.NONE:
        return None

    if player_move == ai_move:
        return GameResult.TIE
    
    # Dictionary ánh xạ nước đi và điểm yếu của nó (Nước đi: Thắng được)
    winning_moves = {
        Move.ROCK: Move.SCISSORS,
        Move.PAPER: Move.ROCK,
        Move.SCISSORS: Move.PAPER
    }
    
    if winning_moves[player_move] == ai_move:
        return GameResult.WIN
        
    return GameResult.LOSS