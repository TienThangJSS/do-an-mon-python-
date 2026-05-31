import pygame
from src.states.base_state import BaseState
from src.settings import WHITE, Move, GameResult, WINDOW_WIDTH, WINDOW_HEIGHT
from src.logic.ai_opponent import get_ai_move
from src.logic.rules import resolve_match
from src.core.assets import assets

class PlayState(BaseState):
    def __init__(self):
        super().__init__()
        pygame.font.init()
        # Khởi tạo các font chữ hiển thị
        self.score_font = pygame.font.SysFont(None, 42)
        self.instruct_font = pygame.font.SysFont(None, 32)

        # Hệ thống Điểm số
        self.player_score = 0
        self.ai_score = 0
        self.reset_round()
        
    def startup(self, persistent_data):
        """Mỗi khi vào lại PlayState, reset điểm số về 0."""
        self.persist = persistent_data
        self.player_score = 0
        self.ai_score = 0
        self.reset_round()

    def reset_round(self):
        self.player_move = Move.NONE
        self.ai_move = Move.NONE
        self.result = None
        self.round_over = False
        
    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            # Nếu ván đấu ĐÃ KẾT THÚC, chờ người chơi bấm Space để chơi tiếp
            if self.round_over:
                if event.key == pygame.K_SPACE:
                    self.reset_round()
                # Nút ESC để quay lại Menu
                elif event.key == pygame.K_ESCAPE:
                    self.next_state = "MENU"
                    self.done = True
                return # Bỏ qua các phím khác

            # Nếu ván đấu ĐANG DIỄN RA, nhận thao tác chọn nước đi
            if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                if event.key == pygame.K_1:
                    self.player_move = Move.ROCK
                elif event.key == pygame.K_2:
                    self.player_move = Move.PAPER
                elif event.key == pygame.K_3:
                    self.player_move = Move.SCISSORS
                    
                # Ngay khi người chơi chọn, AI sẽ ra chiêu và tính kết quả
                self.ai_move = get_ai_move()
                self.result = resolve_match(self.player_move, self.ai_move)
                self.update_score()
                self.round_over = True # Khóa ván đấu lại

    def update_score(self):
        """Cộng điểm và kiểm tra Game Over."""
        if self.result == GameResult.WIN:
            self.player_score += 1
        elif self.result == GameResult.LOSS:
            self.ai_score += 1
            
        # KIỂM TRA ĐIỀU KIỆN KẾT THÚC TRẬN ĐẤU (CHẠM MỐC 3)
        if self.player_score >= 3 or self.ai_score >= 3:
            if self.player_score >= 3:
                self.persist["winner"] = "PLAYER"
            else:
                self.persist["winner"] = "AI"
                
            # Lưu kèm cả điểm số để màn hình GameOver hiển thị
            self.persist["player_score"] = self.player_score
            self.persist["ai_score"] = self.ai_score
                
            self.next_state = "GAME_OVER"
            self.done = True

    def draw(self, surface):
        # MẸO QUAN TRỌNG: Luôn dọn sạch màn hình cũ bằng màu đen trước để CHỐNG TÀN ẢNH hoàn toàn
        surface.fill((0, 0, 0))
        
        # 1. Vẽ Ảnh Nền
        surface.blit(assets.images["background"], (0, 0))
        
        # 2. Vẽ Điểm Số (Có đổ bóng màu đen phía sau giúp dễ nhìn trên nền ảnh sáng)
        p_text = f"PLAYER: {self.player_score}"
        a_text = f"AI: {self.ai_score}"
        
        # Vẽ bóng chữ (Bản copy dịch sang phải dưới 2px)
        p_shadow = self.score_font.render(p_text, True, (0, 0, 0))
        a_shadow = self.score_font.render(a_text, True, (0, 0, 0))
        surface.blit(p_shadow, (52, 22))
        surface.blit(a_shadow, (WINDOW_WIDTH - a_shadow.get_width() - 48, 22))
        
        # Vẽ chữ chính màu trắng lên trên
        p_score_surf = self.score_font.render(p_text, True, WHITE)
        a_score_surf = self.score_font.render(a_text, True, WHITE)
        surface.blit(p_score_surf, (50, 20))
        surface.blit(a_score_surf, (WINDOW_WIDTH - a_score_surf.get_width() - 50, 20))
        
        # 3. Tự động lấy ảnh và tính toán vị trí chuẩn cho Người Chơi (Bên trái)
        if self.player_move == Move.NONE:
            player_img = assets.images["player_waiting"]
        else:
            player_img = assets.images["player_moves"][self.player_move]
            
        player_rect = player_img.get_rect()
        player_rect.left = 0                           # Cách lề trái 80px
        player_rect.centery = WINDOW_HEIGHT // 2 + 70   # Căn giữa theo chiều dọc
        surface.blit(player_img, player_rect)
        
        # 4. Tự động lấy ảnh và tính toán vị trí chuẩn cho AI (Đối xứng bên phải)
        if self.ai_move == Move.NONE:
            ai_img = assets.images["ai_waiting"]
        else:
            ai_img = assets.images["ai_moves"][self.ai_move]
            
        ai_rect = ai_img.get_rect()
        ai_rect.right = WINDOW_WIDTH - 0               # Cách lề phải 80px
        ai_rect.centery = WINDOW_HEIGHT // 2 + 70       # Căn giữa theo chiều dọc
        surface.blit(ai_img, ai_rect)
        
        # 5. Vẽ Giao diện trạng thái ván đấu (Dưới đáy màn hình)
        if not self.round_over:
            # Dòng chữ hướng dẫn khi đang trong lượt chơi - ĐÃ ĐẨY XUỐNG VÙNG NỀN ĐEN
            inst_surf = self.instruct_font.render("Press: [1] Rock  [2] Paper  [3] Scissors", True, WHITE)
            inst_rect = inst_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 25))
            surface.blit(inst_surf, inst_rect)
        else:
            # Vẽ Banner chữ kết quả ván đấu (Căn chuẩn vào chính giữa màn hình)
            if self.result == GameResult.WIN:
                res_img = assets.images["res_win"]
            elif self.result == GameResult.LOSS:
                res_img = assets.images["res_loss"]
            else:
                res_img = assets.images["res_draw"]
            
            res_rect = res_img.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
            surface.blit(res_img, res_rect)
            
            # Hướng dẫn thao tác chuyển lượt - ĐÃ ĐẨY XUỐNG VÙNG NỀN ĐEN
            next_surf = self.instruct_font.render("Press [SPACE] for next round  |  [ESC] for Menu", True, WHITE)
            next_rect = next_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 25))
            surface.blit(next_surf, next_rect)