# Vehicle Sound Classifier (ESP32 + Python)

This project detects and classifies vehicle horn and glass break sounds using a microphone module, ESP32, and machine learning.

## Folder Structure

- `esp32/` — Firmware for ESP32: ADC sampling, feature extraction, and optional inference.
- `data/` — Audio samples: Place `.wav` files for each class here.
- `feature_extraction/` — Python scripts for extracting features from audio files.
- `model_training/` — Python scripts for training and evaluating ML models.
- `deployment/` — Scripts and files for converting and deploying models to ESP32.

## Workflow

1. **Record audio samples** (vehicle horn, glass break) with ESP32 or PC.
2. **Extract features** using `feature_extraction/extract_features.py`.
3. **Train model** with `model_training/train_model.py`.
4. **Evaluate model** with `model_training/evaluate_model.py`.
5. **Deploy model** using scripts in `deployment/`.
6. **Run real-time classification** on ESP32.

## Requirements

- ESP32 board
- Microphone module + bandpass filter
- Python 3.x, `librosa`, `scikit-learn`, `pandas`, `joblib`

## References

- [Librosa documentation](https://librosa.org/doc/latest/index.html)
- [scikit-learn documentation](https://scikit-learn.org/stable/documentation.html)
- [Edge Impulse](https://www.edgeimpulse.com/)
- [TensorFlow Lite Micro](https://www.tensorflow.org/lite/microcontrollers)# Vehicle Sound Classifier

Project overview and workflow for vehicle sound classification using ESP32 and ML/DL models.
