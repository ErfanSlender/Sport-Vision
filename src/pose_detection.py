import cv2
from ultralytics import YOLO
from keypoints_extractor import extract_keypoints
from angle_calculator import calculate_angle
from rep_counter import RepCounter
from exercise_analyzer import ExerciseAnalyzer

def draw_arm(frame, shoulder, elbow, wrist, color):
        shoulder = tuple(map(int, shoulder))
        elbow = tuple(map(int, elbow))
        wrist = tuple(map(int, wrist))
        
        cv2.line(frame, shoulder, elbow, color, 3)
        cv2.line(frame, elbow, wrist, color, 3)
        
        cv2.circle(frame, shoulder, 6, color, -1)
        cv2.circle(frame, elbow, 6, color, -1)
        cv2.circle(frame, wrist, 6, color, -1)

class PoseDetector:
    def __init__(self):
        
        self.model = YOLO('yolov8n-pose.pt')
        self.camera = cv2.VideoCapture(0)
        
        if not self.camera.isOpened():
            raise RuntimeError('Camera could not be opened!')
        
    left_counter = RepCounter()
    right_counter = RepCounter()
    left_analyzer = ExerciseAnalyzer()
    right_analyzer = ExerciseAnalyzer()
        
    def detect(self):
        while True:
            ret, frame = self.camera.read()
            
            if not ret:
                print('Failed to capture frame')
                break
            results = self.model(
                frame,
                conf=0.5,
                verbose=False
            )
            body_points = extract_keypoints(results)
            if body_points is None:
                cv2.putText(frame, 'No Person Detected', (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                cv2.imshow('SportVision AI - Pose Detection', frame)
                if cv2.waitKey(1) == ord("q"):
                    break
                continue
            
            
            left_elbow_angle = calculate_angle(body_points["left_shoulder"], body_points['left_elbow'], body_points['left_wrist'])
            right_elbow_angle = calculate_angle(body_points['right_shoulder'], body_points['right_elbow'], body_points['right_wrist'])
            
            left_reps = self.left_counter.update(left_elbow_angle)
            right_reps = self.right_counter.update(right_elbow_angle)
            
            left_text = (f'Left Angle: {left_elbow_angle:.1f}' if left_elbow_angle is not None else 'Left Angle: N/A')
            right_text = (f'Right Angle: {right_elbow_angle:.1f}' if right_elbow_angle is not None else 'Right Angle: N/A')
            
            
            cv2.putText(frame, f'Left Reps: {left_reps}', (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f'Right  Reps: {right_reps}', (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.putText(frame, left_text, (20, 150), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            cv2.putText(frame, right_text, (20, 190), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            
            
            
            print('Left Reps: ', left_reps)
            print('Right Reps: ', right_reps)
            print('Left Elbow Angle: ', left_elbow_angle)
            print('Left Elbow:', body_points['left_elbow'])
            print('Right_Elbow:', body_points['right_elbow'])
            draw_arm(frame, body_points['left_shoulder'], body_points['left_elbow'], body_points['left_wrist'], (0, 255, 0))
            draw_arm(frame, body_points['right_shoulder'], body_points['right_elbow'], body_points['right_wrist'], (255, 0, 0))
            left_feedback = self.left_analyzer.analyze(left_elbow_angle)
            right_feedback = self.right_analyzer.analyze(right_elbow_angle)
            cv2.putText(frame, f'Left: {left_feedback}', (20, 230), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, f'Right: {right_feedback}', (20, 270), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            annotated_frame = results[0].plot()
            
            cv2.imshow('SportVision AI - Pose Detection', annotated_frame)
            if cv2.waitKey(1) == ord('q'):
                break
            
        self.camera.release()
        cv2.destroyAllWindows()
            
if __name__ == '__main__':
    detector = PoseDetector()
    detector.detect()