from src.crop_recommend import recommend_crop

moisture = 45

crop = recommend_crop(moisture)

print("Recommended Crop:", crop)