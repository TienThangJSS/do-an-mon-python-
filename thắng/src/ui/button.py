import pygame
from src.settings import WHITE, DARK_GRAY, ACCENT_COLOR

class Button:
    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        
        # Trạng thái của nút
        self.is_hovered = False
        
    def draw(self, surface):
        """Vẽ nút lên màn hình, đổi màu nếu chuột đang trỏ vào."""
        color = ACCENT_COLOR if self.is_hovered else WHITE
        
        # Vẽ viền nút (Độ dày 2 pixel)
        pygame.draw.rect(surface, color, self.rect, 2)
        
        # Vẽ chữ bên trong nút
        text_surface = self.font.render(self.text, True, color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
        
    def check_hover(self, mouse_pos):
        """Kiểm tra xem chuột có đang nằm trong khu vực nút hay không."""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        
    def handle_event(self, event):
        """Trả về True nếu nút được click."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # 1 là chuột trái
            if self.is_hovered:
                return True
        return False