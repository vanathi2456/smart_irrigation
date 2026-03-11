import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
data = pd.read_csv("dataset.csv")

# Remove rows with missing soilstatus
data = data.dropna(subset=["soilstatus"])

# Convert soilstatus to numeric
data["soilstatus"] = data["soilstatus"].map({
    "DRY":1,
    "WET":0
})

# Remove any remaining NaN
data = data.dropna()

# Features
X = data[["soil","temp","humidity","tank"]]

# Target
y = data["soilstatus"]

# Train model
model = DecisionTreeClassifier()
model.fit(X,y)

# Save model
joblib.dump(model,"models/irrigation_model.pkl")

print("✅ Model trained successfully")