class BaseState:
    """Abstract base class for all game states."""
    
    def __init__(self):
        self.done = False
        self.quit = False
        self.next_state = None
        self.persist = {} # Dictionary lưu trữ dữ liệu truyền đi
        
    def startup(self, persistent_data):
        """Được gọi khi state bắt đầu. Nhận dữ liệu từ state trước."""
        self.persist = persistent_data
        
    def cleanup(self):
        """Được gọi khi state kết thúc. Trả về dữ liệu cho state tiếp theo."""
        return self.persist
        
    def handle_events(self, event):
        pass
        
    def update(self, dt):
        pass
        
    def draw(self, surface):
        pass