
from ultralytics import YOLO
import cv2
import os
import time
from datetime import datetime
import winsound  # for Windows sound alert

# Create folder for saving images
if not os.path.exists("alerts"):
    os.makedirs("alerts")

# Create log file
log_file = "alerts/alert_log.txt"
if not os.path.exists(log_file):
    with open(log_file, "w") as f:
        f.write("SMART CCTV ALERT LOG\n\n")

# Load YOLO model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)
ret, frame1 = cap.read()
ret, frame2 = cap.read()

img_count = 0
last_saved_time = 0
save_interval = 5  # seconds between alerts

while cap.isOpened():

    # -------- MOTION DETECTION --------
    diff = cv2.absdiff(frame1, frame2)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blur, 25, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    motion_detected = any(cv2.contourArea(c) > 800 for c in contours)

    # -------- YOLO DETECTION --------
    results = model(frame1)
    annotated_frame = results[0].plot()
    person_detected = any(model.names[int(box.cls[0])] == "person" 
                          for r in results 
                          for box in r.boxes)

    # -------- ALERT + SAVE WITH SOUND + LOG --------
    current_time = time.time()
    if person_detected and motion_detected and (current_time - last_saved_time > save_interval):
        cv2.putText(annotated_frame, "ALERT: Suspicious Activity!",
                    (50, 200),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.5,
                    (0, 0, 255),
                    3)

        # Save image
        img_name = f"alerts/alert_{img_count}.jpg"
        cv2.imwrite(img_name, frame1)
        print("Saved:", img_name)

        # Sound alert
        winsound.Beep(1000, 500)  # 1000Hz for 500ms

        # Log event
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(log_file, "a") as f:
            f.write(f"{timestamp} - ALERT: Motion + Person detected, saved {img_name}\n")

        img_count += 1
        last_saved_time = current_time

    cv2.imshow("SMART CCTV PRO", annotated_frame)

    frame1 = frame2
    ret, frame2 = cap.read()
    if not ret:
        break

    if cv2.waitKey(40) == 27:
        break

cap.release()
cv2.destroyAllWindows()  