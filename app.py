from flask import Flask, render_template, request
from src.predict import predict_price
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        present_price = float(request.form["present_price"])
        driven_kms = float(request.form["driven_kms"])
        fuel_type = request.form["fuel_type"]
        selling_type = request.form["selling_type"]
        transmission = request.form["transmission"]
        owner = int(request.form["owner"])
        car_age = int(request.form["car_age"])
        prediction = predict_price(
            present_price,
            driven_kms,
            fuel_type,
            selling_type,
            transmission,
            owner,
            car_age
        )
    return render_template("index.html", prediction=prediction)
if __name__ == "__main__":
    app.run(debug=True)