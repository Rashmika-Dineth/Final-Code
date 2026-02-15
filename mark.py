import cv2
import numpy as np

def pixel_to_robot(u, v, H):
    p = np.array([u, v, 1.0], dtype=np.float32).reshape(3, 1)
    pr = H @ p
    pr = pr / pr[2, 0]
    X = pr[0, 0]
    Y = pr[1, 0]
    return X, Y


def open_image_and_click(image_path, H):
    
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Image not found.")
        return

    display_img = img.copy()

    def mouse_callback(event, x, y, flags, param):
        nonlocal display_img

        if event == cv2.EVENT_LBUTTONDOWN:

            # Convert pixel to robot coordinates
            X, Y = pixel_to_robot(x, y, H)

            # Print to terminal
            print(f"Pixel: ({x}, {y})  ->  Robot: ({X:.2f}, {Y:.2f})")

            # Draw point
            cv2.circle(display_img, (x, y), 5, (0, 0, 255), -1)

            # Put text
            text = f"P({x},{y}) -> R({X:.1f},{Y:.1f})"
            cv2.putText(display_img, text, (x + 10, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, (255, 0, 0), 1)

            cv2.imshow("Image", display_img)

    cv2.imshow("Image", display_img)
    cv2.setMouseCallback("Image", mouse_callback)

    while True:
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

    cv2.destroyAllWindows()

H = np.array([[-2.68889775e-02, -1.13942923e-04,  6.63156774e+01],
              [-4.02595389e-02, -2.58257399e-01,  2.56513422e+02],
              [-2.54401811e-03,  1.08169269e-05,  1.00000000e+00]])

image_path = "img/img.png"  

open_image_and_click(image_path, H)