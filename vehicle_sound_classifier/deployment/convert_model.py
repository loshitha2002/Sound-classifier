import joblib

clf = joblib.load("../model_training/sound_classifier.pkl")
scaler = joblib.load("../model_training/scaler.pkl")

print("Scaler mean:", scaler.mean_)
print("Scaler std:", scaler.scale_)

# For deployment, use Edge Impulse or TensorFlow Lite Micro if you want to deploy
# a neural net model. For decision tree, manually convert thresholds to C.# Convert model for ESP32 (C or TFLite Micro)
# ...conversion code...
