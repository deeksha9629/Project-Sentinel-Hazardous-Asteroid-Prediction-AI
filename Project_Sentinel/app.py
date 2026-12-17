from pathlib import Path
import joblib
import pandas as pd
from flask import Flask, render_template, request

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "saved_model" / "hazardous_asteroid_model.pkl"
app = Flask(__name__)
model = joblib.load(MODEL_PATH)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    if request.method == "POST":
        try:
            values = {
                "relative_velocity": float(request.form["relative_velocity"]),
                "miss_distance": float(request.form["miss_distance"]),
                "absolute_magnitude": float(request.form["absolute_magnitude"]),
                "estimated_diameter": float(request.form["estimated_diameter"])
            }
            if values["relative_velocity"] < 0 or values["miss_distance"] < 0 or values["estimated_diameter"] < 0:
                raise ValueError("Velocity, miss distance and diameter cannot be negative.")
            sample = pd.DataFrame([values], columns=[
                "relative_velocity", "miss_distance",
                "absolute_magnitude", "estimated_diameter"
            ])
            prediction = int(model.predict(sample)[0])
            probability = float(model.predict_proba(sample)[0][1])
            result = {
                "label": "Hazardous" if prediction == 1 else "Non-Hazardous",
                "probability": round(probability * 100, 2),
                "hazardous": prediction == 1
            }
        except ValueError as exc:
            error = str(exc)
        except Exception:
            error = "Prediction failed. Check that the saved model matches these four input features."
    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
