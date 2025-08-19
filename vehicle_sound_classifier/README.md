# Vehicle Sound Classifier (ESP32 + Python)

This project detects and classifies vehicle horn and glass break sounds using a microphone module, ESP32, and machine learning.

## Folder Structure


## Workflow

# Vehicle Sound Classifier

## Project Workflow

### 1. Data Collection
- Record and organize audio samples of vehicle horns and glass breaking.
- Store them in `data/horn/` and `data/glass/`.

### 2. Feature Extraction
- Use `feature_extraction/extract_features.py` to extract features (RMS, ZCR, MFCC, etc.) from audio files.
- Save extracted features to `feature_extraction/features.csv`.

### 3. Model Training
- Use `model_training/train_model.py` to train a classifier (SVM, Random Forest, Neural Network, etc.) on the features.
- Save the trained model as `model_training/sound_classifier.pkl` and scaler as `model_training/scaler.pkl`.
- Evaluate model performance with `model_training/evaluate_model.py`.

### 4. Model Deployment
- Convert the trained model for ESP32 using `deployment/convert_model.py` (to C header or TFLite Micro format).
- Place the converted model in `deployment/tflite_model.h` or `esp32/model.h`.

### 5. ESP32 Integration
- Implement real-time audio sampling and feature extraction in `esp32/main.ino` and `esp32/feature_calc.h`.
- Integrate the model for inference on ESP32.

### 6. Testing & Validation
- Test the system with real sounds to validate classification accuracy.

### 7. Documentation
- Update all `README.md` files with instructions for each step.
4. **Evaluate model** with `model_training/evaluate_model.py`.
5. **Deploy model** using scripts in `deployment/`.
6. **Run real-time classification** on ESP32.
- ESP32 board
- Microphone module + bandpass filter
- Python 3.x, `librosa`, `scikit-learn`, `pandas`, `joblib`
- [scikit-learn documentation](https://scikit-learn.org/stable/documentation.html)
- [Edge Impulse](https://www.edgeimpulse.com/)
- [TensorFlow Lite Micro](https://www.tensorflow.org/lite/microcontrollers)# Vehicle Sound Classifier

Project overview and workflow for vehicle sound classification using ESP32 and ML/DL models.
