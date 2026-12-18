import joblib
import pandas as pd
model = joblib.load("models/car_price_model.pkl")
def predict_price(present_price, driven_kms, fuel_type,
                  selling_type, transmission, owner, car_age):
    input_data = pd.DataFrame([{
        "Present_Price": present_price,
        "Driven_kms": driven_kms,
        "Fuel_Type": fuel_type,
        "Selling_type": selling_type,
        "Transmission": transmission,
        "Owner": owner,
        "Car_Age": car_age
    }])
    prediction = model.predict(input_data)
    return round(float(prediction[0]), 2)
if __name__ == "__main__":
    price = predict_price(
        present_price=5.59,
        driven_kms=27000,
        fuel_type="Petrol",
        selling_type="Dealer",
        transmission="Manual",
        owner=0,
        car_age=12
    )
    print("Predicted Selling Price:", price)