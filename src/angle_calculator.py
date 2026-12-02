import numpy as np

def calculate_angle(a, b, c):
    # a = shoulder _ b = elbow _ c = wrist
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    
    ba = a - b
    bc = c - b 
    
    dot_product = np.dot(ba, bc)
    
    magnitude_ba = np.linalg.norm(ba)
    magnitude_bc = np.linalg.norm(bc)
    if magnitude_ba == 0 or magnitude_bc == 0:
        return None
    
    cosine_angle = dot_product / ( magnitude_ba * magnitude_bc)
    
    cosine_angle = np.clip(cosine_angle, -1.0, 1.0)
    
    angle = np.degrees(np.arccos(cosine_angle))
    return angle