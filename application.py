
from flask import Flask, render_template, request
import numpy as np
import joblib

application = Flask(__name__)

# Load trained model and scaler
model = joblib.load("ridge.pkl")
scaler = joblib.load("scaler.pkl")





@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = [
            float(request.form["Temperature"]),
            float(request.form["RH"]),
            float(request.form["Ws"]),
            float(request.form["Rain"]),
            float(request.form["FFMC"]),
            float(request.form["DMC"]),
            float(request.form["ISI"]),
            int(request.form["Classes"]),
            int(request.form["Region"])
        ]

        import pandas as pd

        columns = [
            "Temperature", "RH", "Ws", "Rain",
            "FFMC", "DMC", "ISI", "Classes", "Region"
        ]

        input_data = pd.DataFrame([features], columns=columns)

        scaled_data = scaler.transform(input_data)

        prediction = model.predict(scaled_data)[0]

        return render_template(
            "index.html",
            prediction=round(float(prediction), 2)
        )

    except (ValueError, KeyError):
        return render_template(
            "index.html",
            error="Please enter valid values."
        )


if __name__ == "__main__":
    app.run(debug=True)
