
#ifndef FEATURE_CALC_H
#define FEATURE_CALC_H

#include <Arduino.h>
#include <math.h>

// Compute Root Mean Square (RMS)
float computeRMS(const int* data, int len) {
  unsigned long sum = 0;
  for (int i = 0; i < len; i++) {
    sum += (data[i] * data[i]);
  }
  return sqrt((float)sum / len);
}

// Compute Zero Crossing Rate (ZCR)
int computeZeroCrossings(const int* data, int len) {
  int count = 0;
  for (int i = 1; i < len; i++) {
    if ((data[i - 1] < 2048 && data[i] > 2048) || (data[i - 1] > 2048 && data[i] < 2048)) {
      count++;
    }
  }
  return count;
}

// ...add more feature calculation functions here as needed...

#endif
