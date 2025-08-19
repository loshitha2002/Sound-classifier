import pandas as pd
import joblib
from sklearn.metrics import confusion_matrix, classification_report

df = pd.read_csv("../feature_extraction/features.csv")
X = df.drop("label", axis=1).values
y = df["label"].values

scaler = joblib.load("scaler.pkl")
clf = joblib.load("sound_classifier.pkl")
X_scaled = scaler.transform(X)

y_pred = clf.predict(X_scaled)
print(confusion_matrix(y, y_pred))
print(classification_report(y, y_pred))# Confusion matrix, accuracy, further evaluation
# ...evaluation code...
