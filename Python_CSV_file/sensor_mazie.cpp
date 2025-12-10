#include <Wire.h>
#include <VL53L0X.h>

// Create 5 instances of VL53L0X
VL53L0X sensor1;
VL53L0X sensor2;
VL53L0X sensor3;
VL53L0X sensor4;
VL53L0X sensor5;

// Define XSHUT pins for each sensor
#define XSHUT1 2
#define XSHUT2 3
#define XSHUT3 4
#define XSHUT4 5
#define XSHUT5 6

void setup() {
  Serial.begin(9600);
  Wire.begin();

  // Initialize XSHUT pins
  pinMode(XSHUT1, OUTPUT);
  pinMode(XSHUT2, OUTPUT);
  pinMode(XSHUT3, OUTPUT);
  pinMode(XSHUT4, OUTPUT);
  pinMode(XSHUT5, OUTPUT);

  // Reset all sensors
  digitalWrite(XSHUT1, LOW);
  digitalWrite(XSHUT2, LOW);
  digitalWrite(XSHUT3, LOW);
  digitalWrite(XSHUT4, LOW);
  digitalWrite(XSHUT5, LOW);
  delay(10);

  // Activate and assign unique addresses to each sensor
  initializeSensor(sensor1, XSHUT1, 0x30);
  initializeSensor(sensor2, XSHUT2, 0x31);
  initializeSensor(sensor3, XSHUT3, 0x32);
  initializeSensor(sensor4, XSHUT4, 0x33);
  initializeSensor(sensor5, XSHUT5, 0x34);

  Serial.println("Sensors initialized successfully!");
}

void loop() {
  // Read distances from each sensor
  int dist1 = sensor1.readRangeSingleMillimeters();
  int dist2 = sensor2.readRangeSingleMillimeters();
  int dist3 = sensor3.readRangeSingleMillimeters();
  int dist4 = sensor4.readRangeSingleMillimeters();
  int dist5 = sensor5.readRangeSingleMillimeters();

  // Print distances
  Serial.print("Sensor 1: ");
  Serial.print(dist1);
  Serial.print(" mm | Sensor 2: ");
  Serial.print(dist2);
  Serial.print(" mm | Sensor 3: ");
  Serial.print(dist3);
  Serial.print(" mm | Sensor 4: ");
  Serial.print(dist4);
  Serial.print(" mm | Sensor 5: ");
  Serial.print(dist5);
  Serial.println(" mm");

  delay(200); // Small delay for stability
}

// Function to initialize a sensor and assign a unique address
void initializeSensor(VL53L0X &sensor, int XSHUT_PIN, int newAddress) {
  digitalWrite(XSHUT_PIN, HIGH); // Activate the sensor
  delay(10);                     // Wait for sensor to boot
  sensor.init();                 // Initialize the sensor
  sensor.setAddress(newAddress); // Set a new I2C address
}
