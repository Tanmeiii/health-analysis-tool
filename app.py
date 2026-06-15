from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")

# Load scaler used
scaler_path = os.path.join(os.path.dirname(__file__), "scaler.pkl")

with open(model_path, "rb") as file:
    model = pickle.load(file)

with open(scaler_path, "rb") as file:
    scaler = pickle.load(file)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = pd.DataFrame([{
            "Stress_Level": float(request.form["stress"]),
            "Cholesterol": float(request.form["cholesterol"]),
            "Blood_Pressure": float(request.form["bp"]),
            "BMI": float(request.form["bmi"]),
            "Age": float(request.form["age"]),
            "MentalHealth": float(request.form["mental"]),
            "Water_Intake": float(request.form["water"]),
            "Sleep_Hours": float(request.form["sleep"]),
            "Heart_Rate": float(request.form["heart"]),
            "Glucose_Level": float(request.form["glucose"])
        }])

        data_scaled = scaler.transform(data)

        prediction = model.predict(data_scaled)[0]

        result = "Healthy ✅" if prediction == 0 else "Unhealthy ⚠️"

        return render_template(
            "index.html",
            prediction_text=result
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction_text=f"Error: {str(e)}"
        )

if __name__ == "__main__":
    app.run(debug=True)