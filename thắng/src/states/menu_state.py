import pygame
from src.states.base_state import BaseState
from src.ui.button import Button # Sửa lỗi cú pháp: import Button từ src.ui.button
from src.settings import BLACK, WHITE, WINDOW_WIDTH, WINDOW_HEIGHT

class MenuState(BaseState):
    def __init__(self):
        super().__init__()
        pygame.font.init()
        self.title_font = pygame.font.SysFont(None, 72)
        self.button_font = pygame.font.SysFont(None, 48)
        
        # Khởi tạo các nút bấm
        center_x = WINDOW_WIDTH // 2 - 100
        self.play_btn = Button(center_x, 250, 200, 60, "PLAY", self.button_font)
        self.settings_btn = Button(center_x, 330, 200, 60, "SETTINGS", self.button_font)
        self.quit_btn = Button(center_x, 410, 200, 60, "QUIT", self.button_font)
        
    def handle_events(self, event):
        # 1. Cập nhật vị trí chuột cho hiệu ứng hover (đổi màu)
        if event.type == pygame.MOUSEMOTION:
            mouse_pos = event.pos
            self.play_btn.check_hover(mouse_pos)
            self.settings_btn.check_hover(mouse_pos)
            self.quit_btn.check_hover(mouse_pos)
            
        # 2. Xử lý click chuột
        if self.play_btn.handle_event(event):
            # Nếu bấm PLAY, chuyển trạng thái sang "PLAY"
            self.next_state = "PLAY"
            self.done = True 
            
        elif self.settings_btn.handle_event(event):
            print("Chua lam man hinh Settings!") # Tạm thời in ra terminal
            
        elif self.quit_btn.handle_event(event):
            # Nếu bấm QUIT, báo cho State Machine thoát game
            self.quit = True

    def draw(self, surface):
        surface.fill(BLACK) # Menu dùng nền đen cho ngầu
        
        # Vẽ Tiêu đề Game
        title_surf = self.title_font.render("oan tu ti", True, WHITE)
        title_rect = title_surf.get_rect(center=(WINDOW_WIDTH//2, 150))
        surface.blit(title_surf, title_rect)
        
        # Vẽ các nút bấm
        self.play_btn.draw(surface)
        self.settings_btn.draw(surface)
        self.quit_btn.draw(surface)