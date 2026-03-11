from src.predict_irrigation import irrigation_decision

result = irrigation_decision(
    soil=25,
    temp=32,
    humidity=65,
    rain=20,
    crop="Rice"
)

print("Irrigation Decision:", result)