import cv2
from ultralytics import YOLO

def extract_keypoints(results):
    if not results:
        return None
    keypoints = results[0].keypoints
    if keypoints is None or len(keypoints.xy) == 0:
        return None
    
    keypoints = results[0].keypoints.xy[0]
    body_points = {
        
        'nose': keypoints[0],
        'left_shoulder': keypoints[5],
        'right_shoulder': keypoints[6],
        'left_elbow': keypoints[7],
        'right_elbow': keypoints[8],
        'left_wrist': keypoints[9],
        'right_wrist': keypoints[10],
        'left_hip': keypoints[11],
        'right_hip': keypoints[12]
    }
    return body_points

class KeypointsExtractor:
    
    def __init__(self):
        self.model = YOLO('yolov8n-pose.pt')
        
    def extract(self, frame):
            
        results = self.model(
            frame,
            conf=0.5,
            verbose=False
        )
            
        if results[0].keypoints is None:
                
            return None
            
        keypoints = results[0].keypoints.xy
            
        if len(keypoints) == 0:
            return None
        return keypoints[0].cpu().numpy()
        
if __name__ == '__main__':
    
    extractor = KeypointsExtractor()
    
    camera = cv2.VideoCapture(0)
    
    while True:
        
        ret, frame = camera.read()
        
        if not ret:
            print('Camera error!')
            break
        
        points = extractor.extract(frame)
        
        if points is not None:
            
            for index, point in enumerate(points):
                
                x, y = point
                print(f'Point {index}: X={x}, Y={y}')
                
        cv2.imshow('SportVision AI', frame)
        if cv2.waitKey(1) == ord('q'):
            break
    camera.release()
    cv2.destroyAllWindows()
            