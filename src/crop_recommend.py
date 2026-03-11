def recommend_crop(avg_moisture):

    if avg_moisture>60:
        return "Rice"

    elif avg_moisture>40:
        return "Tomato"

    elif avg_moisture>25:
        return "Groundnut"

    else:
        return "Corn"