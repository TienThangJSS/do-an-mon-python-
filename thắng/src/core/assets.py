import pygame
import os
from src.settings import Move

class AssetManager:
    """Class chuyên trách việc load và lưu trữ tài nguyên hình ảnh."""
    
    def __init__(self):
        self.gfx_path = os.path.join("assets", "gfx")
        self.images = {}
        
    def load_all(self):
        """Hàm này chỉ được gọi SAU KHI pygame.display.set_mode đã chạy."""
        from src.settings import WINDOW_WIDTH, WINDOW_HEIGHT
        
        # 1. Background (Khít màn hình)
        raw_bg = self._load_image("background.png")
        self.images["background"] = pygame.transform.scale(raw_bg, (WINDOW_WIDTH, WINDOW_HEIGHT))
        
        # HÀM PHỤ: Tự động thu nhỏ nhân vật nhưng GIỮ NGUYÊN TỶ LỆ GỐC (Chống bóp méo)
        def load_char_proportional(filename, target_height=280):
            img = self._load_image(filename)
            orig_w, orig_h = img.get_size()
            
            # Tính toán chiều rộng mới dựa trên tỷ lệ chiều rộng / chiều cao gốc
            aspect_ratio = orig_w / orig_h
            new_w = int(target_height * aspect_ratio)
            
            # Sử dụng smoothscale để ảnh thu nhỏ mượt mà, không bị răng cưa
            return pygame.transform.smoothscale(img, (new_w, target_height))
        
        # 2. Player Sprites (Tự động giữ tỷ lệ chuẩn)
        self.images["player_waiting"] = load_char_proportional("player_waiting.png")
        self.images["player_moves"] = {
            Move.ROCK: load_char_proportional("player_rock.png"),
            Move.PAPER: load_char_proportional("player_paper.png"),
            Move.SCISSORS: load_char_proportional("player_scissors.png")
        }
        
        # 3. AI Sprites (Tự động giữ tỷ lệ chuẩn)
        self.images["ai_waiting"] = load_char_proportional("ai_waiting.png")
        self.images["ai_moves"] = {
            Move.ROCK: load_char_proportional("ai_rock.png"),
            Move.PAPER: load_char_proportional("ai_paper.png"),
            Move.SCISSORS: load_char_proportional("ai_scissors.png")
        }
        
        # 4. Result Text Images
        self.images["res_win"] = self._load_image("result_win.png")
        self.images["res_loss"] = self._load_image("result_loss.png")
        self.images["res_draw"] = self._load_image("result_draw.png")
        
        # 5. Match Over Screens
        self.images["match_win"] = self._load_image("match_win.png")
        self.images["match_loss"] = self._load_image("match_loss.png")

    def _load_image(self, filename):
        path = os.path.join(self.gfx_path, filename)
        try:
            return pygame.image.load(path).convert_alpha()
        except pygame.error as e:
            print(f"Loi load anh {filename}: {e}")
            return pygame.Surface((1, 1))

# Khởi tạo instance trống trước
assets = AssetManager()