class RepCounter:
    def __init__(self):
        self.counter = 0
        
        self.stage = None
    
    def update(self, angle):
        if angle is None:
            return self.counter
        
        if angle > 160:
            
            if self.stage == 'UP':
                self.counter += 1
            self.stage = 'DOWN'
        elif angle < 50:
            self.stage = 'UP'
        return self.counter