import os
import librosa
import numpy as np
import pandas as pd

DATA_DIR = "../data"
CLASSES = ["horn", "glass"]
FEATURES = []

for label in CLASSES:
    folder = os.path.join(DATA_DIR, label)
    for fname in os.listdir(folder):
        if fname.endswith(".wav"):
            fpath = os.path.join(folder, fname)
            y, sr = librosa.load(fpath, sr=None)
            mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
            centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
            bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=sr)
            rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
            zcr = librosa.feature.zero_crossing_rate(y)
            rms = librosa.feature.rms(y=y)

            feature_vector = np.hstack([
                np.mean(mfccs, axis=1),
                np.std(mfccs, axis=1),
                np.mean(centroid),
                np.mean(bandwidth),
                np.mean(rolloff),
                np.mean(zcr),
                np.mean(rms)
            ])
            FEATURES.append(np.hstack([feature_vector, label]))

columns = [f"mfcc_{i}" for i in range(13)] + [f"mfcc_std_{i}" for i in range(13)] + [
    "centroid", "bandwidth", "rolloff", "zcr", "rms", "label"
]
df = pd.DataFrame(FEATURES, columns=columns)
df.to_csv("features.csv", index=False)# Python: Feature extraction from audio files
# ...feature extraction code...
