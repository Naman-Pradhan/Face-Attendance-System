import cv2
import csv
import os
from datetime import datetime

# Ask user name
name = input("Enter your name: ")

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Create CSV file if it doesn't exist
if not os.path.exists("attendance.csv"):
    with open("attendance.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Date", "Time"])

# Webcam
cap = cv2.VideoCapture(0)

attendance_marked = False
status_text = "Scanning..."

while True:
    success, img = cap.read()

    if not success:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    # Draw rectangle around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(
            img,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            img,
            "FACE DETECTED",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # Mark attendance only once
    if len(faces) > 0 and not attendance_marked:

        current_date = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")

        already_marked = False

        with open("attendance.csv", "r") as file:
            data = file.readlines()

        for line in data:
            if name in line and current_date in line:
                already_marked = True
                break

        if not already_marked:
            with open("attendance.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([name, current_date, current_time])
                file.flush()
            status_text = "Attendance Marked"
            print("Attendance Marked!")
        else:
            status_text = "Already Marked Today"
            print("Attendance Already Marked Today!")

        attendance_marked = True

    # Status text
    if attendance_marked:
        cv2.putText(
            img,
            "Attendance Marked",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.putText(
    img,
    status_text,
    (20, 80),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 255),
    2
    )

    cv2.putText(
    img,
    f"Faces Detected: {len(faces)}",
    (20, 120),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (255, 255, 0),
    2
    )
    
    cv2.imshow("Face Attendance System", img)

    # ESC key to exit
    key = cv2.waitKey(1)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()