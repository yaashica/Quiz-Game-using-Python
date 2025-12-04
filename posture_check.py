import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import time
import math

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def calculate_angle(a, b, c):
    """
    Calculate the angle (in degrees) between vector BA and BC
    a, b, c: (x,y) tuples for points A, B (vertex) and C.
    """
    ba = np.array(a) - np.array(b)
    bc = np.array(c) - np.array(b)
    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0))
    return np.degrees(angle)

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

last_state = None         # To track previous state for voice alerts
bad_posture_start = None  # For continuous bad posture timing

# Define threshold angle for bad posture. 
# For instance, if the angle between the shoulder-hip line and vertical is >25 degrees, mark as bad.
BAD_POSTURE_ANGLE_THRESHOLD = 25  

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = pose.process(frame_rgb)

    if result.pose_landmarks:
        mp_draw.draw_landmarks(frame, result.pose_landmarks, mp_pose.POSE_CONNECTIONS)
        landmarks = result.pose_landmarks.landmark
        h, w, _ = frame.shape

        # Get key landmarks (using left side as example; you can mirror for right side)
        left_shoulder = (landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x * w,
                         landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y * h)
        left_hip = (landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x * w,
                    landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y * h)
        # A point directly below the shoulder (vertical reference)
        vertical_point = (left_shoulder[0], left_shoulder[1] + 100)

        # Calculate the angle between the shoulder-hip vector and the vertical
        angle = calculate_angle(left_hip, left_shoulder, vertical_point)

        # Debug prints for monitoring
        cv2.putText(frame, f"Angle: {angle:.2f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        print(f"Shoulder: {left_shoulder}, Hip: {left_hip}, Angle: {angle:.2f}")

        if angle > BAD_POSTURE_ANGLE_THRESHOLD:
            cv2.putText(frame, "Bad Posture! Sit Straight!", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            if bad_posture_start is None:
                bad_posture_start = time.time()
            # If bad posture persists for more than 10 seconds
            if time.time() - bad_posture_start >= 10:
                if last_state != "bad_long":
                    speak("You've been bending for a while. Please sit straight and adjust your posture.")
                    last_state = "bad_long"
            else:
                if last_state != "bad":
                    speak("Warning! Your posture seems off. Please sit straight.")
                    last_state = "bad"
        else:
            cv2.putText(frame, "Good Posture", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
            if last_state != "good":
                speak("Great! Your posture is good.")
                last_state = "good"
            bad_posture_start = None

    cv2.imshow("Posture Detection", frame)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
