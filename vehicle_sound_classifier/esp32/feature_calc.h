// Functions #pragma once
#include <math.h>

float computeRMS(const int* data, int len) {
  unsigned long sum = 0;
  for (int i = 0; i < len; i++) {
    sum += (data[i] * data[i]);
  }
  return sqrt((float)sum / len);
}

int computeZeroCrossings(const int* data, int len) {
  int count = 0;
  for (int i = 1; i < len; i++) {
    if ((data[i - 1] < 2048 && data[i] > 2048) || (data[i - 1] > 2048 && data[i] < 2048)) {
      count++;
    }
  }
  return count;
}for feature calculation (RMS, ZCR, etc.)
// ...feature calculation functions...
