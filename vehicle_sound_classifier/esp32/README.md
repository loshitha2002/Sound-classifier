# ESP32 Firmware

This folder contains the ESP32 firmware for ADC sampling and feature extraction.

## Files

- `main.cpp`: Main firmware for sampling audio and calculating RMS/ZCR features.
- `feature_calc.h`: Helper functions for RMS and zero-crossing rate calculation.

## Usage

1. Connect your microphone module and bandpass filter output to ESP32 ADC pin (default: GPIO34).
2. Flash the firmware.
3. Open serial monitor to view RMS and ZCR output.

## Next Steps

- Implement model inference using a deployed classifier.
- Send extracted features to PC or use for real-time classification.# ESP32 Setup Instructions

Instructions for setting up the ESP32 firmware, ADC sampling, and feature extraction.
