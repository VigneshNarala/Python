// Define sensor pins
#define LEFT_SENSOR A0
#define LEFT_CENTER_SENSOR A1
#define CENTER_SENSOR A2
#define RIGHT_CENTER_SENSOR A3
#define RIGHT_SENSOR A4

// Define motor pins
#define LEFT_MOTOR_FORWARD 3
#define LEFT_MOTOR_BACKWARD 5
#define RIGHT_MOTOR_FORWARD 6
#define RIGHT_MOTOR_BACKWARD 9

// Threshold value to detect a black line
#define THRESHOLD 500

void setup() {
  // Initialize sensors as input
  pinMode(LEFT_SENSOR, INPUT);
  pinMode(LEFT_CENTER_SENSOR, INPUT);
  pinMode(CENTER_SENSOR, INPUT);
  pinMode(RIGHT_CENTER_SENSOR, INPUT);
  pinMode(RIGHT_SENSOR, INPUT);

  // Initialize motor pins as output
  pinMode(LEFT_MOTOR_FORWARD, OUTPUT);
  pinMode(LEFT_MOTOR_BACKWARD, OUTPUT);
  pinMode(RIGHT_MOTOR_FORWARD, OUTPUT);
  pinMode(RIGHT_MOTOR_BACKWARD, OUTPUT);

  // Begin serial communication for debugging
  Serial.begin(9600);
}

void loop() {
  // Read sensor values
  int left = analogRead(LEFT_SENSOR);
  int left_center = analogRead(LEFT_CENTER_SENSOR);
  int center = analogRead(CENTER_SENSOR);
  int right_center = analogRead(RIGHT_CENTER_SENSOR);
  int right = analogRead(RIGHT_SENSOR);

  // Debugging: Print sensor values to Serial Monitor
  Serial.print("Sensors: ");
  Serial.print(left); Serial.print(" ");
  Serial.print(left_center); Serial.print(" ");
  Serial.print(center); Serial.print(" ");
  Serial.print(right_center); Serial.print(" ");
  Serial.println(right);

  // Line-following logic
  if (center > THRESHOLD) {
    // Move forward if the center sensor detects the line
    moveForward();
  } else if (left_center > THRESHOLD) {
    // Turn slightly left if the left-center sensor detects the line
    turnSlightLeft();
  } else if (right_center > THRESHOLD) {
    // Turn slightly right if the right-center sensor detects the line
    turnSlightRight();
  } else if (left > THRESHOLD) {
    // Turn sharply left if the far-left sensor detects the line
    turnSharpLeft();
  } else if (right > THRESHOLD) {
    // Turn sharply right if the far-right sensor detects the line
    turnSharpRight();
  } else {
    // Stop if no sensor detects the line
    stopMotors();
  }

  delay(50); // Small delay for stability
}

// Motor control functions
void moveForward() {
  analogWrite(LEFT_MOTOR_FORWARD, 200);
  analogWrite(RIGHT_MOTOR_FORWARD, 200);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}

void turnSlightLeft() {
  analogWrite(LEFT_MOTOR_FORWARD, 100);
  analogWrite(RIGHT_MOTOR_FORWARD, 200);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}

void turnSlightRight() {
  analogWrite(LEFT_MOTOR_FORWARD, 200);
  analogWrite(RIGHT_MOTOR_FORWARD, 100);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}

void turnSharpLeft() {
  analogWrite(LEFT_MOTOR_FORWARD, 0);
  analogWrite(RIGHT_MOTOR_FORWARD, 200);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}

void turnSharpRight() {
  analogWrite(LEFT_MOTOR_FORWARD, 200);
  analogWrite(RIGHT_MOTOR_FORWARD, 0);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}

void stopMotors() {
  analogWrite(LEFT_MOTOR_FORWARD, 0);
  analogWrite(RIGHT_MOTOR_FORWARD, 0);
  analogWrite(LEFT_MOTOR_BACKWARD, 0);
  analogWrite(RIGHT_MOTOR_BACKWARD, 0);
}
