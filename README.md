# Algerian Forest Fire Prediction

## Overview
A Machine Learning web application that predicts the Fire Weather Index (FWI) using meteorological and fire-weather features from the Algerian Forest Fires dataset.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Ridge Regression
- Flask
- HTML and CSS

## Machine Learning Workflow
1. Data cleaning and preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature engineering and selection
4. Feature scaling using StandardScaler
5. Model training using Ridge Regression
6. Model evaluation
7. Flask web application for predictions

## Features
- User-friendly web interface
- FWI prediction from weather conditions
- Pre-trained model and scaler
- Input validation

## Project Structure
```text
Algerian-Forest-Fire-Prediction/
├── app.py
├── ridge.pkl
├── scaler.pkl
├── requirements.txt
├── test_model.py
├── Algerian_forest_fires_cleaned_dataset.csv
├── 2.0-EDA And FE Algerian Forest Fires.ipynb
├── 3.0-Model Training.ipynb
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Installation and Execution

1. Clone the repository:
```bash
git clone https://github.com/vamshitanniru245-cmyk/Algerian-Forest-Fire-Prediction.git
```

2. Navigate into the project:
```bash
cd Algerian-Forest-Fire-Prediction
```

3. Create and activate a virtual environment:
```bash
python -m venv venv
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python app.py
```

6. Open in your browser:
```text
http://127.0.0.1:5000
```

## Model
The application uses Ridge Regression to predict the Fire Weather Index (FWI).

The trained model and feature scaler are saved as `ridge.pkl` and `scaler.pkl`.

## Author
Vamshi Tanniru

GitHub: https://github.com/vamshitanniru245-cmyk
