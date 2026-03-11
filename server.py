from flask import Flask, request
import pandas as pd
import datetime
import os
import joblib

app = Flask(__name__)

DATA_FILE = "dataset.csv"

# Load existing dataset
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["time","soil","soilstatus","temp","humidity","tank"])

# Load ML model
model = joblib.load("models/irrigation_model.pkl")

@app.route("/")
def home():
    return "Smart Agriculture Server Running"

@app.route("/sensor")
def sensor():

    global df

    try:
        soil = int(request.args.get("soil",0))
        soilstatus = request.args.get("soilstatus","NA")
        temp = float(request.args.get("temp",0))
        hum = float(request.args.get("hum",0))
        tank = int(request.args.get("tank",0))

        new_row = {
            "time": datetime.datetime.now(),
            "soil": soil,
            "soilstatus": soilstatus,
            "temp": temp,
            "humidity": hum,
            "tank": tank
        }

        # Add new row
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

        # Save to CSV
        df.to_csv(DATA_FILE, index=False)

        print("Saved:", new_row)

        return "OK"

    except Exception as e:
        print("Error:", e)
        return "Bad Request",400


app.run(host="0.0.0.0", port=5000)