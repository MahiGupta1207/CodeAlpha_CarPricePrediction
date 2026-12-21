# Car Price Prediction 

A Machine Learning project that predicts the selling price of a used car based on its features using regression algorithms and a Flask web application.

## Project Overview

The objective of this project is to estimate the resale price of a used car based on factors such as its original price, kilometres driven, fuel type, transmission, ownership history, and age.

The project compares multiple machine learning models and uses the best-performing model to generate predictions through a web interface.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Flask
- HTML and CSS
- Joblib
- Git and GitHub

## Dataset

The project uses the car dataset provided for the CodeAlpha internship.

**Dataset shape:** 301 rows × 9 columns.

Important features include:
- Present Price
- Kilometres Driven
- Fuel Type
- Selling Type
- Transmission
- Previous Owners
- Year

**Target variable:** Selling Price

## Data Preprocessing

- Removed unnecessary columns such as Car_Name.
- Created a new feature called Car_Age.
- Applied One-Hot Encoding to categorical features.
- Used median imputation for numerical features.
- Split the dataset into training and testing sets (80:20).

## Machine Learning Models

Three regression algorithms were trained and compared:

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 1.216 | 1.866 | 0.849 |
| Random Forest | 0.644 | 0.966 | 0.959 |
| Gradient Boosting | 0.583 | 0.927 | 0.963 |

**Best Model: Gradient Boosting Regressor**

R² Score: 0.963 (96.3%)

## Web Application

The trained model is integrated with Flask.

Users can enter car details and receive an estimated selling price through the web interface.

### Application Screenshot

![Car Price Prediction Result](screenshots/prediction_result.png)

## Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/MahiGupta1207/CodeAlpha_CarPricePrediction.git
```

2. Navigate to the project folder:

```bash
cd CodeAlpha_CarPricePrediction
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Train the model:

```bash
python src/train_model.py
```

6. Start the Flask application:

```bash
python app.py
```

7. Open your browser:

```text
http://127.0.0.1:5000/
```

## Project Structure

```text
CodeAlpha_CarPricePrediction/
│
├── data/
│   └── car data.csv
│
├── models/
│   └── car_price_model.pkl
│
├── notebooks/
│
├── screenshots/
│   └── prediction_result.png
│
├── src/
│   ├── data_preprocessing.py
│   ├── train_model.py
│   └── predict.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Author

**Mahi Gupta**

GitHub: [MahiGupta1207](https://github.com/MahiGupta1207)

---

*Developed as part of the CodeAlpha Data Science Internship.*