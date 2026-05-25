
# import cv2
# import json
# import numpy as np
# from ultralytics import YOLO
# from shapely.geometry import Point, Polygon
# from alerts.alert import alert

# # ------------------- IOU FUNCTION -------------------
# def iou(boxA, boxB):
#     xA = max(boxA[0], boxB[0])
#     yA = max(boxA[1], boxB[1])
#     xB = min(boxA[2], boxB[2])
#     yB = min(boxA[3], boxB[3])

#     interArea = max(0, xB - xA) * max(0, yB - yA)
#     if interArea == 0:
#         return 0.0

#     boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
#     boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

#     return interArea / float(boxAArea + boxBArea - interArea)


# # ------------------- LOAD MODEL -------------------
# model = YOLO("models/livestock_yolo.pt")

# # ------------------- LOAD FENCE -------------------
# with open("fence/fence_points.json") as f:
#     fence_pts = json.load(f)

# fence_polygon = Polygon(fence_pts)

# # ------------------- VIDEO INPUT -------------------
# cap = cv2.VideoCapture("video2.mp4")

# # ------------------- TRACK STATE -------------------
# track_states = {}

# # ------------------- MAIN LOOP -------------------
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model.track(frame, persist=True, conf=0.55, tracker="bytetrack.yaml")

#     annotated = frame.copy()

#     if results[0].boxes.id is not None:

#         raw_boxes = results[0].boxes.xyxy.cpu().numpy()
#         raw_ids = results[0].boxes.id.cpu().numpy()

#         # ---------- FILTER DUPLICATE BOXES ----------
#         boxes = []
#         ids = []

#         for i, box in enumerate(raw_boxes):
#             keep = True
#             for fbox in boxes:
#                 if iou(box, fbox) > 0.6:   # heavy overlap
#                     keep = False
#                     break
#             if keep:
#                 boxes.append(box)
#                 ids.append(raw_ids[i])

#         # ---------- PROCESS FINAL BOXES ----------
#         for box, track_id in zip(boxes, ids):

#             x1, y1, x2, y2 = map(int, box)
#             cx = int((x1 + x2) / 2)
#             cy = int((y1 + y2) / 2)

#             point = Point(cx, cy)
#             inside = fence_polygon.contains(point)

#             if track_id not in track_states:
#                 track_states[track_id] = inside

#             # ----------- BREACH DETECTION -----------
#             if track_states[track_id] and not inside:
#                 print("🚨 FENCE BREACH DETECTED")
#                 alert()

#                 cv2.putText(annotated, "BREACH!", (50, 80),
#                             cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

#             track_states[track_id] = inside

#             # ---------- DRAW ----------
#             cv2.rectangle(annotated, (x1, y1), (x2, y2), (0, 255, 0), 2)
#             cv2.circle(annotated, (cx, cy), 4, (0, 0, 255), -1)
#             cv2.putText(annotated, f"ID {int(track_id)}",
#                         (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
#                         0.6, (255, 255, 0), 2)

#     # Draw fence
#     cv2.polylines(annotated, [np.array(fence_pts)], True, (255, 0, 0), 3)

#     cv2.imshow("Fence Breach Detection", annotated)

#     if cv2.waitKey(1) & 0xFF == 27:
#         break

# cap.release()
# cv2.destroyAllWindows()


# import cv2                                                Sample 2

# import cv2
# import json
# import numpy as np
# from ultralytics import YOLO
# from shapely.geometry import Point, Polygon
# from alerts.alert import alert


# # ------------------- IOU FUNCTION -------------------
# def iou(boxA, boxB):
#     xA = max(boxA[0], boxB[0])
#     yA = max(boxA[1], boxB[1])
#     xB = min(boxA[2], boxB[2])
#     yB = min(boxA[3], boxB[3])

#     interArea = max(0, xB - xA) * max(0, yB - yA)
#     if interArea == 0:
#         return 0.0

#     boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
#     boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

#     return interArea / float(boxAArea + boxBArea - interArea)


# # ------------------- LOAD MODEL -------------------
# model = YOLO("models/livestock_yolo.pt")

# # ------------------- VIDEO INPUT -------------------
# cap = cv2.VideoCapture("video2.mp4")

# if not cap.isOpened():
#     print("❌ Error: Cannot open video")
#     exit()

# # Get actual video resolution
# actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# # ------------------- LOAD FENCE -------------------
# with open("fence/fence_points.json") as f:
#     fence_data = json.load(f)

# fence_pts_raw = fence_data["points"]
# saved_w = fence_data["width"]
# saved_h = fence_data["height"]

# # Scale points to match actual video resolution
# scale_x = actual_w / saved_w
# scale_y = actual_h / saved_h

# fence_pts = [[int(p[0] * scale_x), int(p[1] * scale_y)] for p in fence_pts_raw]
# fence_polygon = Polygon(fence_pts)

# print(f"✅ Fence loaded | Saved: {saved_w}x{saved_h} | Video: {actual_w}x{actual_h} | Scale: ({scale_x:.2f}, {scale_y:.2f})")

# # ------------------- TRACK STATE -------------------
# track_states = {}

# # ------------------- MAIN LOOP -------------------
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model.track(frame, persist=True, conf=0.55, tracker="bytetrack.yaml")

#     annotated = frame.copy()

#     if results[0].boxes.id is not None:

#         raw_boxes = results[0].boxes.xyxy.cpu().numpy()
#         raw_ids = results[0].boxes.id.cpu().numpy()

#         # ---------- FILTER DUPLICATE BOXES ----------
#         boxes = []
#         ids = []

#         for i, box in enumerate(raw_boxes):
#             keep = True
#             for fbox in boxes:
#                 if iou(box, fbox) > 0.6:
#                     keep = False
#                     break
#             if keep:
#                 boxes.append(box)
#                 ids.append(raw_ids[i])

#         # ---------- PROCESS FINAL BOXES ----------
#         for box, track_id in zip(boxes, ids):

#             x1, y1, x2, y2 = map(int, box)
#             cx = int((x1 + x2) / 2)
#             cy = int((y1 + y2) / 2)

#             point = Point(cx, cy)
#             inside = fence_polygon.contains(point)

#             if track_id not in track_states:
#                 track_states[track_id] = inside

#             # ----------- BREACH DETECTION -----------
#             if track_states[track_id] and not inside:
#                 print(f"🚨 FENCE BREACH DETECTED — ID {int(track_id)}")
#                 alert()

#                 cv2.putText(annotated, "BREACH!", (50, 80),
#                             cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

#             track_states[track_id] = inside

#             # ---------- DRAW ----------
#             color = (0, 255, 0) if inside else (0, 0, 255)
#             cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
#             cv2.circle(annotated, (cx, cy), 4, (0, 0, 255), -1)
#             cv2.putText(annotated, f"ID {int(track_id)}",
#                         (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
#                         0.6, (255, 255, 0), 2)

#     # Draw fence polygon
#     cv2.polylines(annotated, [np.array(fence_pts)], True, (255, 0, 0), 3)

#     cv2.imshow("Fence Breach Detection", annotated)

#     if cv2.waitKey(1) & 0xFF == 27:
#         break

# cap.release()
# cv2.destroyAllWindows()

#              Sample 3
import cv2
import json
import numpy as np
from ultralytics import YOLO
from shapely.geometry import Point, Polygon
from alerts.alert import alert


# ------------------- MOVEMENT FUNCTION -------------------
def is_moving(history, threshold=10):
    if len(history) < 2:
        return False

    x1, y1 = history[-2]
    x2, y2 = history[-1]

    distance = np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    return distance > threshold


# ------------------- LOAD MODEL -------------------
model = YOLO("models/yolo26n.pt")




# ------------------- VIDEO INPUT -------------------
cap = cv2.VideoCapture("VideoProject2.mp4")

if not cap.isOpened():
    print("❌ Error: Cannot open video")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30.0

delay = max(1, int(1000 / fps))

actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(f"Video FPS: {fps:.1f}")


# ------------------- LOAD FENCE -------------------
with open("fence/fence_points.json") as f:
    fence_data = json.load(f)

fence_pts_raw = fence_data["points"]
saved_w = fence_data["width"]
saved_h = fence_data["height"]

scale_x = actual_w / saved_w
scale_y = actual_h / saved_h

fence_pts = [
    [int(p[0] * scale_x), int(p[1] * scale_y)]
    for p in fence_pts_raw
]

fence_polygon = Polygon(fence_pts)

print(
    f"Fence loaded | Saved: {saved_w}x{saved_h} | "
    f"Video: {actual_w}x{actual_h}"
)


# ------------------- TRACKING STATE -------------------
track_states = {}

frame_num = 0


# ------------------- MAIN LOOP -------------------
while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_num += 1

    results = model.track(
        frame,
        persist=True,
        conf=0.25,
        tracker="bytetrack.yaml"
    )

    annotated = frame.copy()

    if results[0].boxes.id is not None:

        raw_classes = (
            results[0].boxes.cls.cpu().numpy()
        )

        raw_confs = (
            results[0].boxes.conf.cpu().numpy()
        )

        raw_boxes = (
            results[0].boxes.xyxy.cpu().numpy()
        )

        raw_ids = (
            results[0].boxes.id.cpu().numpy()
        )

        # Use ALL detections (no filtering)
        boxes = raw_boxes
        ids = raw_ids
        orig_indices = list(
            range(len(raw_boxes))
        )

        moving_count = 0
        inside_count = 0

        # ---------------- PROCESS BOXES ----------------
        for j, (box, track_id) in enumerate(
            zip(boxes, ids)
        ):

            orig_i = orig_indices[j]

            cls = int(raw_classes[orig_i])
            conf = raw_confs[orig_i]

            x1, y1, x2, y2 = map(int, box)

            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            point = Point(cx, cy)

            inside = fence_polygon.contains(
                point
            )

            # -------- TRACK STATE --------
            if track_id not in track_states:

                track_states[track_id] = {
                    "inside": inside,
                    "first_frame": frame_num,
                    "last_frame": frame_num,
                    "history": [(cx, cy)],
                }

            else:

                state = track_states[track_id]

                state["history"].append(
                    (cx, cy)
                )

                state["history"] = (
                    state["history"][-30:]
                )

                state["last_frame"] = frame_num

                state["inside"] = inside

            state = track_states[track_id]

            moving = is_moving(
                state["history"]
            )

            if moving:
                moving_count += 1

            if state["inside"]:
                inside_count += 1

            # -------- BREACH DETECTION --------
            if (
                state["inside"]
                and not inside
            ):
                print(
                    f"🚨 FENCE BREACH — "
                    f"ID {int(track_id)} "
                    f"({model.names[cls]})"
                )

                # alert()


                #     "BREACH!",
                #     (50, 80),
                #     cv2.FONT_HERSHEY_SIMPLEX,
                #     1,
                #     (0, 0, 255),
                #     3,
                # )

            # -------- COLOR LOGIC --------

            if moving:
                color = (0, 255, 255)

            elif state["inside"]:
                color = (0, 255, 0)

            else:
                color = (0, 0, 255)

            thickness = 3

            # -------- DRAW BOX --------
            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                color,
                thickness,
            )

            # center point
            cv2.circle(
                annotated,
                (cx, cy),
                5,
                (0, 0, 255),
                -1,
            )

            # -------- LABEL --------
            class_name = model.names[cls]

            status = [f"ID{int(track_id)}"]
            if state["inside"]:
                status.append("INSIDE")
            else:
                status.append("OUTSIDE")
            label = " | ".join(status)

            cv2.putText(
                annotated,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2,
            )

            # -------- TRAIL --------
            history = state["history"]

            if len(history) > 1:

                for k in range(
                    1,
                    len(history)
                ):

                    alpha = (
                        k
                        / len(history)
                    )

                    trail_color = (
                        int(255 * alpha),
                        0,
                        int(255 * (1 - alpha)),
                    )

                    cv2.line(
                        annotated,
                        history[k - 1],
                        history[k],
                        trail_color,
                        2,
                    )

        # -------- CLEANUP LOST TRACKS --------
        to_remove = []

        for tid in track_states:

            if (
                frame_num
                - track_states[tid][
                    "last_frame"
                ]
                > 30
            ):
                to_remove.append(tid)

        for tid in to_remove:
            del track_states[tid]

        total_count = len(track_states)

        # -------- STATS DISPLAY --------
        cv2.putText(
            annotated,
            f"Detected: {total_count}",
            (50, actual_h - 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2,
        )

        cv2.putText(
            annotated,
            f"Inside: {inside_count}",
            (50, actual_h - 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
        )

        cv2.putText(
            annotated,
            f"Moving: {moving_count}",
            (50, actual_h - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2,
        )

    # -------- DRAW FENCE --------
    cv2.polylines(
        annotated,
        [np.array(fence_pts)],
        True,
        (255, 0, 0),
        3,
    )
    
    cv2.namedWindow("Fence Breach Detection", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Fence Breach Detection", 1280, 720)
    cv2.imshow("Fence Breach Detection", annotated)
    
    if (
        cv2.waitKey(delay)
        & 0xFF
        == 27
    ):
        break


cap.release()

cv2.destroyAllWindows()