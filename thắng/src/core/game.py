import pygame
import sys
from src.settings import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, TITLE
from src.core.assets import assets

class Game:
    def __init__(self, state_machine):
        pygame.init()
        # 1. Khởi tạo màn hình trước
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)) 
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # 2. SAU ĐÓ mới tiến hành load toàn bộ ảnh
        assets.load_all()
        
        self.state_machine = state_machine
        self.running = True

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.state_machine.handle_events(event)
            
            if not self.state_machine.update(dt):
                self.running = False
                
            self.state_machine.draw(self.screen)
            pygame.display.flip()
            
        pygame.quit()
        sys.exit()