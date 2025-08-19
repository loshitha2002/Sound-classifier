// ESP32 firmwar#include <Arduino.h>
#include "feature_calc.h"

#define ADC_PIN 34
#define SAMPLE_RATE 8000
#define BUFFER_SIZE 1024

int samples[BUFFER_SIZE];

void setup() {
  Serial.begin(115200);
}

void loop() {
  // Collect audio samples
  for (int i = 0; i < BUFFER_SIZE; i++) {
    samples[i] = analogRead(ADC_PIN);
    delayMicroseconds(1000000 / SAMPLE_RATE);
  }
  // Extract features
  float rms = computeRMS(samples, BUFFER_SIZE);
  int zcr = computeZeroCrossings(samples, BUFFER_SIZE);

  Serial.print("RMS: ");
  Serial.print(rms);
  Serial.print(" ZCR: ");
  Serial.println(zcr);

  // TODO: If model is deployed, use classify(features) here

  delay(500);
}e: ADC sampling & feature extraction
// ...main logic here...
