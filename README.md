# 🦾 Hand Gesture Controlled Gripper — Robotics Project
### Robotics | Group 3

---

## 📌 Overview

**Hand Gripper** is a robotics project where our group designed, 3D printed,
assembled, and programmed a **robotic hand gripper** controlled by hand
gestures. The gripper uses an Arduino-based servo system and Python-based
hand gesture detection to open and close its claws, grabbing and releasing
objects on command.

> **Group 3:** Andrei Delasalas, Mia Bracy, Justin Quinde, Angelee Sullivan-Quintana

---

## 📁 Project Files

| File | Description |
|------|-------------|
| [`hand (1) (1).py`](Hand%20Gripper/hand%20(1)%20(1).py) | Python script — hand gesture detection & control |
| [`hand_gesture_gripper (1).ino`](Hand%20Gripper/hand_gesture_gripper%20(1).ino) | Arduino sketch — servo motor control logic |
| [`Mighty Lahdi-Albar.stl`](Hand%20Gripper/Mighty%20Lahdi-Albar.stl) | 3D model file — final gripper design (STL) |
| [`Robotics Project - Group 3.pdf`](Hand%20Gripper/Robotics%20Project%20-%20Group%203.pdf) | Full project presentation & documentation |

---

## 🎯 Project Summary

### 1️⃣ Original Design
The initial gripper design was modular with many separate parts and joints,
allowing for more movement options and a detailed grabbing mechanism.
However, it had too many parts, higher chance of failure at weak points,
and alignment problems — leading the team to redesign.

### 2️⃣ New Design & Modifications
The final design (sourced from [Thingiverse](https://www.thingiverse.com/thing:66918))
was chosen for its:
- ✅ Simpler design — fewer parts, easier to build
- ✅ Stronger structure — top and bottom plates add stability
- ✅ Lower chance of errors — fewer weak points
- ✅ Cleaner mechanical system — smoother gear movement

### 3️⃣ GUI Overview
A graphical interface was implemented allowing users to interact with
the gripper system through visual controls and real-time feedback.

### 4️⃣ Hand Gesture & Control Logic
- The gripper could open and close to pick up objects
- Python handles hand gesture recognition via camera input
- Arduino receives serial commands to control the servo motor
- Commands: `open`, `close`, `+` (increase angle), `-` (decrease angle),
  or `0-180` (direct angle control)

### 5️⃣ Challenges & Outcomes

| Challenge | Solution |
|-----------|----------|
| 🖨️ Print tolerance errors — parts didn't fit perfectly | Sanded down certain areas so pieces fit and move properly |
| 🔧 Assembly alignment — positioning errors after sanding | Multiple test fittings and adjustments until working properly |
| 💻 Code — connecting hand gestures to Arduino (camera doesn't work in Arduino) | Used Arduino serial commands to demonstrate gripper control |

---

## 🛠️ Technologies Used

- **Python** — Hand gesture detection & serial communication
- **Arduino (C++)** — Servo motor control
- **3D Printing** — Physical gripper fabrication (STL model)
- **Servo Motor** — Physical actuation of gripper claws
- **MediaPipe / OpenCV** — Hand tracking (gesture recognition)

---

## 🚀 How to Run

### Arduino (Gripper Control)
1. Open `hand_gesture_gripper (1).ino` in Arduino IDE
2. Upload to your Arduino board
3. Open Serial Monitor to send manual commands:
   - `open` → opens the gripper
   - `close` → closes the gripper
   - `+` → increases angle by 5°
   - `-` → decreases angle by 5°
   - `0-180` → moves directly to that angle

### Python (Hand Gesture Detection)
1. Install dependencies:
```bash
   pip install opencv-python mediapipe pyserial
```
2. Run the gesture script:
```bash
   python "hand (1) (1).py"
```
3. Show hand gestures to camera to control the gripper in real time.

### 3D Model
- Open `Mighty Lahdi-Albar.stl` in any slicer software
  (e.g., Cura, PrusaSlicer) to view or print the gripper model.

---

## 📄 Documentation

> 📎 See `Robotics Project - Group 3.pdf` for the full presentation
> including design evolution, code explanation, challenges, and conclusions.

---

## 🏁 Conclusion

Our group successfully printed, assembled, and controlled a robotic gripper
that functions as a working system. The project demonstrated how small
mechanical and coding adjustments can significantly affect a robot's overall
performance, and deepened our understanding of how robotics can be built and
controlled through both assembly and programming.

---

## 👥 Authors

**Andrei Delasalas · Mia Bracy · Justin Quinde · Angelee Sullivan-Quintana**

- GitHub: [@asq2000](https://github.com/asq2000)
- Email: [angeleesq3@gmail.com](mailto:angeleesq3@gmail.com)

---

## 📚 Course

**Robotics — Group 3 Final Project**

---

*Built with 🦾 servos, 🐍 Python, and a lot of sanding*
