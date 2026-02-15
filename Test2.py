import numpy as np
import cv2

# Pixel coordinates (image points)
img_pts = np.array([
    [ 92, 343],  
    [532, 347],  
    [ 88,  94],  
    [535,  98]  
], dtype=np.float32)

# Corresponding robot coordinates 
robot_pts = np.array([
    [106, -382],  
    [-118, -385], 
    [104, -257],  
    [-121, -261] 
], dtype=np.float32)

# H Matrix computation
H, mask = cv2.findHomography(img_pts, robot_pts, method=0)

print("Homography matrix H:")
print(H)

# Mappinbg
def pixel_to_robot(u, v, H):

    p = np.array([u, v, 1.0], dtype=np.float32).reshape(3, 1)
    pr = H @ p
    pr = pr / pr[2, 0] 
    X = pr[0, 0]
    Y = pr[1, 0]
    return X, Y

# Test with one of the calibration points
X_pred, Y_pred = pixel_to_robot(213, 167, H)
print("Predicted:", X_pred, Y_pred, "Actual:", 43, -292)
#  Predicted: 41.66194255467636 -293.8397249527455 Actual: 43 -292

# Validate your mapping  each calibration point (ui, vi)
for i in range(4): 
    u, v = img_pts[i]
    X_pred, Y_pred = pixel_to_robot(u, v, H)
    X_actual, Y_actual = robot_pts[i]
    print(f"P{i+1}: Predicted ({X_pred:.1f},{Y_pred:.1f}) | Actual ({X_actual},{Y_actual})")