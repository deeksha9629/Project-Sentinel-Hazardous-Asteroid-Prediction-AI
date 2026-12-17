PROJECT SENTINEL — SIMPLE WEBSITE

SETUP
1. Copy app.py, templates, static, and requirements.txt into your Project_Sentinel folder.
2. Ensure your saved model is at:
   saved_model/hazardous_asteroid_model.pkl
3. Open Anaconda Prompt and cd to your Project_Sentinel folder.
4. Install requirements:
   pip install -r requirements.txt
5. Run:
   python app.py
6. Open http://127.0.0.1:5000

The website expects the model's four features in this order:
relative_velocity, miss_distance, absolute_magnitude, estimated_diameter.

Use the model produced by your project notebook. The probability shown is the
model's hazardous-class score, not an official NASA impact probability.
# 🚀 Project Sentinel – Hazardous Asteroid Prediction AI

An AI-powered Machine Learning project that predicts whether Near-Earth Objects (NEOs) are potentially hazardous based on their physical and orbital characteristics.

## 📌 Project Overview

Project Sentinel aims to identify potentially hazardous asteroids using machine learning techniques. It analyzes asteroid-related parameters such as estimated diameter, relative velocity, miss distance, and absolute magnitude to classify objects as hazardous or non-hazardous.

The project includes a complete machine learning workflow, from data preprocessing and exploratory data analysis to model development, explainability, and web application deployment.

## 🎯 Objectives

- Analyze Near-Earth Object (NEO) data.
- Identify patterns and characteristics associated with hazardous asteroids.
- Perform data preprocessing and feature engineering.
- Train and evaluate multiple machine learning models.
- Understand feature importance and model predictions.
- Deploy the trained model through a simple web interface.

## 📂 Dataset

**Dataset:** `neo.csv`

- Total records: 90,836
- Total original attributes: 10
- Target variable: `hazardous`

### Important Features

| Feature | Description |
|---|---|
| `est_diameter_min` | Minimum estimated asteroid diameter |
| `est_diameter_max` | Maximum estimated asteroid diameter |
| `relative_velocity` | Relative velocity of the asteroid |
| `miss_distance` | Distance between the asteroid and Earth |
| `absolute_magnitude` | Measure related to the asteroid's brightness |
| `hazardous` | Indicates whether the asteroid is potentially hazardous |

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Development Environment:** Jupyter Notebook
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, XGBoost
- **Model Explainability:** Feature Importance, Permutation Importance
- **Model Saving:** Joblib
- **Web Development:** Flask, HTML, CSS

## ⚙️ Project Workflow

The project is organized into six major phases:

1. **Data Preparation & Preprocessing** – Loading the dataset, checking data quality, handling unnecessary columns, and preparing the target variable.

2. **Exploratory Data Analysis (EDA)** – Understanding data distributions, class imbalance, feature relationships, and patterns through visualizations.

3. **Feature Engineering & Selection** – Creating meaningful features and preparing input variables for model training.

4. **Model Development** – Training and evaluating machine learning algorithms, including Logistic Regression, Decision Tree, Random Forest, and XGBoost.

5. **Explainability & Visualization** – Analyzing feature importance and understanding the factors influencing model predictions.

6. **Deployment** – Integrating the trained machine learning model into a Flask-based web application.

## 📊 Machine Learning Models

The following algorithms are explored:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

Model evaluation includes:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score

Since the dataset contains imbalanced target classes, multiple evaluation metrics are considered rather than relying only on accuracy.

## 🌐 Web Application

Project Sentinel includes a simple web interface where users can enter asteroid parameters and receive a machine learning prediction.

**Input parameters:**
- Relative Velocity
- Miss Distance
- Absolute Magnitude
- Estimated Diameter

**Output:**
- Predicted classification
- Hazard probability

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Project-Sentinel-Hazardous-Asteroid-Prediction-AI.git
```

### 2. Navigate to the project folder

```bash
cd Project-Sentinel-Hazardous-Asteroid-Prediction-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the web application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000
```

## 📁 Repository Structure

```text
Project-Sentinel-Hazardous-Asteroid-Prediction-AI/
│
├── saved_model/
│   └── hazardous_asteroid_model.pkl
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── hazardous_asteroid_prediction_final.ipynb
├── neo.csv
├── requirements.txt
└── README.md
```

## 🔮 Future Enhancements

- Integrate updated Near-Earth Object datasets.
- Explore advanced machine learning and deep learning models.
- Improve model performance through further hyperparameter optimization.
- Develop interactive asteroid data visualizations.
- Enhance the web application with additional analytical features.

## ⚠️ Disclaimer

This project is developed for educational and research purposes. Its predictions are based on a machine learning model trained on the available dataset. They should not be considered official asteroid hazard assessments or substitutes for scientific monitoring by space agencies.

## 👩‍💻 Project Information

**Project Name:** Project Sentinel – Hazardous Asteroid Prediction AI

**Domain:** Artificial Intelligence & Machine Learning

**Project Type:** Machine Learning and Web Application

**Repository:** Project-Sentinel-Hazardous-Asteroid-Prediction-AI

---

*Turning asteroid data into intelligent predictions with Machine Learning. 🚀*
