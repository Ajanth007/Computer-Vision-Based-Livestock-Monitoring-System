import cv2
import json
import numpy as np
import os

points = []

def draw(event, x, y, flags, param):
    global points

    if event == cv2.EVENT_LBUTTONDOWN:
        points.append([x, y])
        print("Point added:", x, y)

    elif event == cv2.EVENT_RBUTTONDOWN:
        if len(points) > 0:
            points.pop()
            print("Last point removed")


# ------------------- LOAD VIDEO -------------------
cap = cv2.VideoCapture("../VideoProject2.mp4")

if not cap.isOpened():
    print("❌ Cannot open video")
    exit()

ret, frame = cap.read()

if not ret:
    print("❌ Cannot read frame")
    exit()

frame_h, frame_w = frame.shape[:2]

cap.release()

print("Resolution:", frame_w, frame_h)

# ------------------- WINDOW -------------------
cv2.namedWindow("Draw Fence", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("Draw Fence", draw)

while True:

    temp = frame.copy()

    for p in points:
        cv2.circle(temp, tuple(p), 5, (0, 0, 255), -1)

    if len(points) > 1:
        cv2.polylines(temp, [np.array(points)], True, (255, 0, 0), 2)

    cv2.putText(
        temp,
        "Left Click: Add | Right Click: Undo | ENTER: Save | ESC: Exit",
        (15, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2,
    )

    cv2.imshow("Draw Fence", temp)

    key = cv2.waitKey(20) & 0xFF

    if key == 13:

        if len(points) < 3:
            print("❌ Need at least 3 points to form a fence")
            continue

        break

    if key == 27:
        print("❌ Cancelled")
        cv2.destroyAllWindows()
        exit()

cv2.destroyAllWindows()

# ------------------- SAVE -------------------
# os.makedirs("fence", exist_ok=True)

file_path = "../fence/fence_points.json"

with open(file_path, "w") as f:
    json.dump(
        {
            "points": points,
            "width": frame_w,
            "height": frame_h,
        },
        f,
        indent=4,
    )

print("Saved points:", points)
print(f"✅ Fence saved successfully → {file_path}")
print(f"JSON content: {json.dumps({'points': points, 'width': frame_w, 'height': frame_h}, indent=4)}")
