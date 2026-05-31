class StateMachine:
    """Manages the active game state and handles transitions."""
    
    def __init__(self, states_dict, start_state):
        self.states = states_dict
        self.state_name = start_state
        self.state = self.states[self.state_name]
        # Bắt đầu game với một dictionary trống
        self.state.startup({})
        
    def update(self, dt):
        if self.state.quit:
            return False # Signal the game loop to terminate
            
        if self.state.done:
            self.flip_state()
            
        self.state.update(dt)
        return True
        
    def draw(self, surface):
        self.state.draw(surface)
        
    def handle_events(self, event):
        self.state.handle_events(event)
        
    def flip_state(self):
        """Xử lý tắt state cũ và bật state mới, kèm theo truyền dữ liệu."""
        self.state.done = False
        previous_state = self.state_name
        self.state_name = self.state.next_state
        
        # 1. Lấy dữ liệu từ state cũ trước khi đóng nó
        persistent_data = self.state.cleanup()
        
        # 2. Chuyển sang state mới
        self.state = self.states[self.state_name]
        
        # 3. Bơm dữ liệu vào state mới
        self.state.startup(persistent_data)