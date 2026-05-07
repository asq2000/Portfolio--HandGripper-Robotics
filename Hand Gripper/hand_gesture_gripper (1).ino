/*
  hand_gesture_gripper.ino
  ========================
  Paired with hand.py (Python + MediaPipe camera).
  
  Python sends:  <angle>;   e.g. <36>;
  Arduino reads the angle and moves the servo.

  Wiring
  ──────
  Servo signal → A2
  Servo VCC    → 5V (external supply recommended for stability)
  Servo GND    → GND
  LED (built-in) → pin 13 (blinks on each received angle)
*/

#include <Servo.h>

Servo gripper;

const int SERVO_PIN = A2;
const int LED_PIN   = 13;

// Serial receive buffer
#define BUF_SIZE 8
char buffer[BUF_SIZE];
int  bufIndex = 0;
bool reading  = false;

// Keep angle in safe range for the gripper
int clampAngle(int a) {
  if (a < 0)  return 0;
  if (a > 60) return 60;
  return a;
}

void setup() {
  Serial.begin(9600);
  gripper.attach(SERVO_PIN);
  pinMode(LED_PIN, OUTPUT);

  gripper.write(0);  // start closed
  Serial.println("READY");
}

void loop() {
  // Read all available bytes from Python
  while (Serial.available() > 0) {
    char c = Serial.read();

    if (c == '<') {
      // Start of a new message
      bufIndex = 0;
      reading  = true;
    }
    else if (c == '>' && reading) {
      // End of message — parse and move
      buffer[bufIndex] = '\0';
      int angle = atoi(buffer);
      angle = clampAngle(angle);

      gripper.write(angle);

      // Quick LED blink to confirm receipt
      digitalWrite(LED_PIN, HIGH);
      delay(30);
      digitalWrite(LED_PIN, LOW);

      reading  = false;
      bufIndex = 0;
    }
    else if (reading) {
      // Accumulate digits
      if (bufIndex < BUF_SIZE - 1) {
        buffer[bufIndex++] = c;
      }
    }
    // ';' and anything outside a message is ignored
  }
}
