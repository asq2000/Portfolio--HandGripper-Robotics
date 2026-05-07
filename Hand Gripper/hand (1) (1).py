import cv2
import mediapipe as mp
import serial
import serial.tools.list_ports
import time

# ── Auto-detect Arduino port ──────────────────────────────────────────────────
def find_arduino():
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        if any(k in p.description.lower() for k in ["arduino", "usbmodem", "usbserial", "ch340", "cp210"]):
            return p.device
    if ports:
        print("Arduino not found by name. Available ports:")
        for p in ports:
            print(f"  {p.device} — {p.description}")
        return ports[0].device
    return "/dev/tty.usbmodem1401"  # fallback — change if needed (Mac) or use COM3 (Windows)

Aport = find_arduino()
print(f"Connecting to: {Aport}")

try:
    arduino = serial.Serial(port=Aport, baudrate=9600, timeout=1)
    time.sleep(2)  # wait for Arduino to reset after connection
    print("Connected to Arduino!")
except Exception as e:
    print(f"Could not connect to Arduino: {e}")
    arduino = None

# ── Finger count → servo angle ────────────────────────────────────────────────
FINGER_TO_ANGLE = {
    0: 0,   # fist  → fully closed
    1: 12,
    2: 24,
    3: 36,
    4: 48,
    5: 60,  # open hand → fully open
}

def write_angle(angle):
    """Send angle to Arduino in format <angle>; """
    if arduino:
        msg = f"<{angle}>;"
        arduino.write(msg.encode("utf-8"))

# ── MediaPipe setup ───────────────────────────────────────────────────────────
mp_hands   = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands      = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

TIP_IDS = [4, 8, 12, 16, 20]  # thumb, index, middle, ring, pinky

def count_fingers(hand_landmarks, handedness_label):
    """Count extended fingers. Uses hand side for correct thumb detection."""
    lm    = hand_landmarks.landmark
    count = 0

    # Thumb — side-aware (x-axis comparison)
    if handedness_label == "Right":
        if lm[TIP_IDS[0]].x < lm[TIP_IDS[0] - 1].x:
            count += 1
    else:
        if lm[TIP_IDS[0]].x > lm[TIP_IDS[0] - 1].x:
            count += 1

    # Index, middle, ring, pinky — tip y above PIP y = extended
    for tip in TIP_IDS[1:]:
        if lm[tip].y < lm[tip - 2].y:
            count += 1

    return count

# ── Main loop ─────────────────────────────────────────────────────────────────
cap        = cv2.VideoCapture(0)
last_angle = -1
last_send  = 0
SEND_INTERVAL = 0.15  # seconds between serial writes (avoids flooding Arduino)

print("Ready! Show 0-5 fingers to control the gripper. Press 'q' to quit.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame   = cv2.flip(frame, 1)
    rgb     = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    finger_count = 0
    angle        = 0

    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_lm, hand_info in zip(results.multi_hand_landmarks,
                                       results.multi_handedness):
            label        = hand_info.classification[0].label  # "Left" or "Right"
            finger_count = count_fingers(hand_lm, label)
            angle        = FINGER_TO_ANGLE[finger_count]

            mp_drawing.draw_landmarks(frame, hand_lm, mp_hands.HAND_CONNECTIONS)

            now = time.time()
            if angle != last_angle and (now - last_send) >= SEND_INTERVAL:
                write_angle(angle)
                last_angle = angle
                last_send  = now

    cv2.putText(frame, f"Fingers: {finger_count}", (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2, cv2.LINE_AA)
    cv2.putText(frame, f"Angle:   {angle} deg", (10, 95),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 200, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, f"Port: {Aport}", (10, 135),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (180, 180, 180), 1, cv2.LINE_AA)

    cv2.imshow("Hand Gesture Gripper  |  press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
if arduino:
    arduino.close()
