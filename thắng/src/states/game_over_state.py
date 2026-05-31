import pygame
from src.states.base_state import BaseState
from src.ui.button import Button
from src.settings import WHITE, BLACK, WINDOW_WIDTH
from src.core.assets import assets

class GameOverState(BaseState):
    def __init__(self):
        super().__init__()
        pygame.font.init()
        self.score_font = pygame.font.SysFont(None, 48)
        self.btn_font = pygame.font.SysFont(None, 36)
        
        center_x = WINDOW_WIDTH // 2 - 100
        # Đẩy tọa độ y của các nút xuống dưới cùng màn hình (420 và 490)
        self.replay_btn = Button(center_x, 420, 200, 50, "PLAY AGAIN", self.btn_font)
        self.menu_btn = Button(center_x, 490, 200, 50, "MAIN MENU", self.btn_font)

    def handle_events(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.replay_btn.check_hover(event.pos)
            self.menu_btn.check_hover(event.pos)
            
        if self.replay_btn.handle_event(event):
            self.next_state = "PLAY"
            self.done = True
            
        elif self.menu_btn.handle_event(event):
            self.next_state = "MENU"
            self.done = True

    def draw(self, surface):
        # 1. XÓA TÀN ẢNH BẰNG CÁCH VẼ LẠI BACKGROUND (Hoặc dùng surface.fill(BLACK))
        surface.blit(assets.images["background"], (0, 0))
        
        # (Tùy chọn) Vẽ một lớp phủ màu đen bán trong suốt để làm tối nền đi 
        # giúp banner và điểm số nổi bật hơn
        overlay = pygame.Surface((WINDOW_WIDTH, 600))
        overlay.set_alpha(128) # Độ mờ 50%
        overlay.fill(BLACK)
        surface.blit(overlay, (0, 0))
        
        # 2. Vẽ Banner Win/Loss (Căn giữa theo trục ngang, đẩy lên cao một chút)
        winner = self.persist.get("winner", "UNKNOWN")
        if winner == "PLAYER":
            over_img = assets.images["match_win"]
        else:
            over_img = assets.images["match_loss"]
            
        over_rect = over_img.get_rect(center=(WINDOW_WIDTH//2, 200))
        surface.blit(over_img, over_rect)
        
        # 3. Vẽ Điểm số cuối cùng
        player_score = self.persist.get("player_score", 0)
        ai_score = self.persist.get("ai_score", 0)
        final_score_text = f"Final Score: Player {player_score} - AI {ai_score}"
        
        # Vẽ bóng đen cho chữ (Shadow) để dễ đọc hơn
        shadow_surf = self.score_font.render(final_score_text, True, BLACK)
        surface.blit(shadow_surf, shadow_surf.get_rect(center=(WINDOW_WIDTH//2 + 2, 332)))
        
        score_surf = self.score_font.render(final_score_text, True, WHITE)
        surface.blit(score_surf, score_surf.get_rect(center=(WINDOW_WIDTH//2, 330)))
        
        # 4. Vẽ các nút bấm
        self.replay_btn.draw(surface)
        self.menu_btn.draw(surface)