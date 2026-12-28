import pickle
import pandas as pd
with open("models/crop_model.pkl", "rb") as file:
    model = pickle.load(file)

print("SMART CROP INTELLIGENCE SYSTEM")
print("--------------------------------")
temperature = float(input("Enter Temperature: "))
humidity = float(input("Enter Humidity: "))
rainfall = float(input("Enter Rainfall: "))
nitrogen = float(input("Enter Nitrogen: "))
phosphorus = float(input("Enter Phosphorus: "))
potassium = float(input("Enter Potassium: "))
ph = float(input("Enter Soil pH: "))
input_data = pd.DataFrame([{
    "Temperature": temperature,
    "Humidity": humidity,
    "Rainfall": rainfall,
    "Nitrogen": nitrogen,
    "Phosphorus": phosphorus,
    "Potassium": potassium,
    "pH": ph
}])
prediction = model.predict(input_data)
print("\nRecommended Crop:", prediction[0])
print("\nCrop Prediction Completed!")