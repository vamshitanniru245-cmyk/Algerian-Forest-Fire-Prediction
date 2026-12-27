import joblib

model = joblib.load("ridge.pkl")
scaler = joblib.load("scaler.pkl")

print("Model loaded successfully!")
print("Scaler loaded successfully!")
print("Model:", model)
print("Scaler:", scaler)