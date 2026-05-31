import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.game import Game
from src.core.state_machine import StateMachine

# Import cả Menu và Play state
from src.states.menu_state import MenuState
from src.states.play_state import PlayState 
from src.states.game_over_state import GameOverState

def main():
    # Đăng ký các màn hình của game
    states = {
        "MENU": MenuState(),
        "PLAY": PlayState(),
        "GAME_OVER": GameOverState()
    }
    
    # KHỞI ĐỘNG GAME Ở TRẠNG THÁI "MENU"
    machine = StateMachine(states, "MENU")
    
    game = Game(machine)
    game.run()

if __name__ == "__main__":
    main()