class ExerciseAnalyzer:
    
    def __init__(self):
        self.feedback = "Start Exercise"
    def analyze(self, angle):
        if angle is None:
            self.feedback = "Body Not Detected"
        elif angle > 160:
            self.feedback = "Extend Your Arm"
        elif angle < 50:
            self.feedback = "Good Curl"
        else:
            self.feedback = "Keep Moving"
        return self.feedback