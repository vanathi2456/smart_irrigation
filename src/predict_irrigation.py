import pickle
import numpy as np

model = pickle.load(open("models/irrigation_model.pkl","rb"))

def irrigation_decision(soil, temp, humidity, rain, crop):

    crop_dict = {
        "Rice":0,
        "Tomato":1,
        "Groundnut":2,
        "Corn":3
    }

    crop_val = crop_dict[crop]

    input_data = np.array([[soil,temp,humidity,rain,crop_val]])

    result = model.predict(input_data)

    return result[0]