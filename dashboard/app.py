import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import requests
import os
import joblib
from streamlit_autorefresh import st_autorefresh

# ------------------------------
# AUTO REFRESH (every 5 seconds)
# ------------------------------
st_autorefresh(interval=5000)

# ------------------------------
# WEATHER API CONFIG
# ------------------------------
API_KEY = "ae66af53951ff4d67afe84fe5ff19919"
LAT = 11.0168
LON = 76.9558

def get_weather_forecast():
    url = f"https://api.openweathermap.org/data/2.5/onecall?lat={LAT}&lon={LON}&exclude=minutely,daily,alerts&units=metric&appid={API_KEY}"

    try:
        response = requests.get(url, timeout=5).json()
    except:
        st.warning("⚠️ Weather API connection failed")
        return 25,50,0,0

    if "current" not in response:
        return 25,50,0,0

    current_temp = response['current']['temp']
    current_humidity = response['current']['humidity']
    current_rain = response['current'].get('rain',{}).get('1h',0)

    predicted_rain = sum(
        hour.get("rain",{}).get("1h",0) for hour in response['hourly'][:12]
    )

    return current_temp,current_humidity,current_rain,predicted_rain


# ------------------------------
# LOAD DATASET (REAL SENSOR DATA)
# ------------------------------
DATA_FILE = "dataset.csv"

if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    st.error("dataset.csv not found")
    st.stop()

if len(df) == 0:
    st.warning("No sensor data available yet")
    st.stop()

# latest sensor values
latest = df.iloc[-1]

soil = latest["soil"]
temperature_sensor = latest["temp"]
humidity_sensor = latest["humidity"]
tank_level = latest["tank"]

# ------------------------------
# LOAD AI MODEL
# ------------------------------
current_dir = os.path.dirname(__file__)
model_path = os.path.join(current_dir,"..","models","irrigation_model.pkl")

if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    st.error("Model file not found. Run train_model.py first.")
    st.stop()

# ------------------------------
# LANGUAGE SELECTOR
# ------------------------------
language = st.sidebar.selectbox(
"Select Language / மொழி தேர்வு",
["English","Tamil"]
)

def translate(en,ta):
    return ta if language=="Tamil" else en

st.title(translate(
"🌾 Smart Farm AI Dashboard",
"🌾 ஸ்மார்ட் பண்ணை AI டாஷ்போர்டு"
))

# ------------------------------
# WEATHER DATA
# ------------------------------
temp,humidity,rain,predicted_rain = get_weather_forecast()

st.subheader(translate("🌤 Weather Data","🌤 வானிலை தகவல்"))

st.write(translate("Temperature:","வெப்பநிலை:"),temp,"°C")
st.write(translate("Humidity:","ஈரப்பதம்:"),humidity,"%")
st.write(translate("Rainfall (last hour):","மழை அளவு:"),rain,"mm")
st.write(translate("Predicted Rain (12h):","எதிர்பார்க்கப்படும் மழை:"),f"{predicted_rain:.2f} mm")

# ------------------------------
# REAL SENSOR DATA
# ------------------------------
st.subheader(translate("🌱 Live Sensor Data","🌱 நேரடி சென்சார் தரவு"))

col1,col2,col3 = st.columns(3)

col1.metric("Soil Sensor",soil)
col2.metric("Temperature",temperature_sensor)
col3.metric("Humidity",humidity_sensor)

# ------------------------------
# AI IRRIGATION PREDICTION
# ------------------------------
st.subheader(translate(
"🤖 AI Irrigation Decision",
"🤖 AI பாசன முடிவு"
))

input_data = np.array([[soil,temperature_sensor,humidity_sensor,tank_level]])

prediction = model.predict(input_data)

RAIN_THRESHOLD = 10
SOIL_THRESHOLD = 700

if predicted_rain > RAIN_THRESHOLD:
    st.warning(
        translate(
        "Heavy rain expected. Stop irrigation.",
        "அதிக மழை எதிர்பார்க்கப்படுகிறது. பாசனம் நிறுத்தவும்."
        )
    )

elif soil > SOIL_THRESHOLD or prediction[0]==1:
    st.success(
        translate(
        "Irrigation Required (Motor ON)",
        "பாசனம் தேவை (மோட்டார் இயக்கவும்)"
        )
    )

else:
    st.info(
        translate(
        "No Irrigation Needed (Motor OFF)",
        "பாசனம் தேவையில்லை (மோட்டார் நிறுத்தவும்)"
        )
    )

# ------------------------------
# SENSOR GRAPHS
# ------------------------------
st.subheader(translate(
"📈 Sensor Trends",
"📈 சென்சார் மாற்றங்கள்"
))

st.line_chart(df[["temp","humidity"]])
st.line_chart(df["soil"])

# ------------------------------
# FARM HEATMAP
# ------------------------------
st.subheader(translate(
"🗺 Farm Moisture Heatmap",
"🗺 பண்ணை ஈரப்பத ஹீட்மேப்"
))

moisture_data = np.array([
[40,35,20,15],
[45,30,18,12],
[50,28,22,16],
[55,33,25,19]
])

fig,ax = plt.subplots()
sns.heatmap(moisture_data,annot=True,cmap="YlGnBu",ax=ax)
st.pyplot(fig)

# ------------------------------
# WATER TANK
# ------------------------------
st.subheader(translate(
"🚰 Water Tank Level",
"🚰 நீர் தொட்டி நிலை"
))

tank_percentage = min(max(int(tank_level*100),0),100)

st.progress(tank_percentage)

if tank_level == 0:
    st.error("Tank Empty")

# ------------------------------
# FARM ANALYTICS
# ------------------------------
st.subheader(translate(
"📊 Farm Analytics",
"📊 பண்ணை பகுப்பாய்வு"
))

st.write(df.tail())

st.write(
translate("Average Temperature:","சராசரி வெப்பநிலை:"),
df["temp"].mean()
)

st.write(
translate("Average Humidity:","சராசரி ஈரப்பதம்:"),
df["humidity"].mean()
)

# ------------------------------
# CROP RECOMMENDATION
# ------------------------------
st.subheader(translate(
"🌾 Crop Recommendation",
"🌾 பயிர் பரிந்துரை"
))

if soil < 400:
    st.success("Recommended Crop: Rice")
elif soil < 700:
    st.info("Recommended Crop: Maize")
else:
    st.warning("Recommended Crop: Millet")

# ------------------------------
# SIDEBAR INFO
# ------------------------------
st.sidebar.markdown("---")

st.sidebar.info(
"""
ESP8266 / ESP32 Integration Active

Live Data Source:
dataset.csv

Sensors:
• Soil Moisture  
• Temperature  
• Humidity  
• Tank Level  

Dashboard auto updates every 5 seconds
"""
)