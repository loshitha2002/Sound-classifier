# Model Deployment

This folder contains scripts for converting trained models to formats suitable for ESP32 inference.

## Files


## Usage

# Deployment Instructions

## How to Deploy the Model to ESP32

1. Use `convert_model.py` to convert your trained model to C header or TFLite Micro format.
2. Save the converted model as `tflite_model.h` or `esp32/model.h`.
3. Integrate the converted model into the ESP32 firmware for real-time inference.
