# Diabetes Prediction Web App

A Flask-based web application that predicts whether a person is diabetic or non-diabetic using a trained Logistic Regression model.

## Features

- User-friendly web interface built with HTML templates
- Takes health-related inputs from the user
- Uses a trained Logistic Regression model for prediction
- Displays prediction results instantly
- Scaled input data using a saved scaler object

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML

## Project Structure

```
diabetes-prediction/
│
├── diabetesapp.py
├── model.pkl
├── scale.pkl
│
├── templates/
│   ├── home.html
│   ├── form.html
│   └── result.html
│
└── README.md
```

## Input Features

The model uses the following medical parameters:

1. Pregnancies
2. Glucose
3. Blood Pressure
4. Skin Thickness
5. Insulin
6. BMI
7. Diabetes Pedigree Function (DPF)
8. Age

## How It Works

1. User opens the home page.
2. User navigates to the prediction form.
3. User enters the required medical details.
4. Input data is converted into a DataFrame.
5. Data is normalized using the saved scaler (`scale.pkl`).
6. The Logistic Regression model (`model.pkl`) predicts the outcome.
7. The result is displayed as:
   - **Diabetic**
   - **Non-Diabetic**

## Installation

### Clone the repository

```bash
git clone https://github.com/harshitbhandari23/diabetes-predicition.git
cd diabetes-predicition
```

### Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install flask pandas scikit-learn joblib
```

## Run the Application

```bash
python diabetesapp.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Model Information

- Algorithm: Logistic Regression
- Input Scaling: StandardScaler
- Model Storage: Joblib (`model.pkl`)
- Scaler Storage: Joblib (`scale.pkl`)

## Screenshots

You can add screenshots of:

- Home Page
- Prediction Form
- Result Page

## Future Improvements

- Deploy the application on Render or Railway
- Add input validation
- Improve UI using Bootstrap
- Add probability/confidence score
- Support multiple ML models

## Author

**Harshit Bhandari**

GitHub: https://github.com/harshitbhandari23
