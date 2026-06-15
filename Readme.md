## Health Analysis Tool
AI-powered health analysis tool that predicts overall health status using machine learning based on vital health indicators such as stress, cholesterol, blood pressure, BMI, age, mental health, water intake, sleep, heart rate, and glucose levels. Built with Flask for real-time health risk assessment.

## Features 
1. Health Prediction
2. Risk Analysis
3. Real-time Assessment
4. ML-based Diagnosis

## Tech Stack
- HTML 
- CSS
- Flask
- Machine Learning

## Model Description
* Trained and optimized a Random Forest Classifier with 
    1. Accuracy - 91%
    2. Precision - 90%
    3. Recall - 94%
* Performed detailed Exploratory Data Analysis (EDA) on healthcare dataset
* Applied feature selection by removing low-contributing parameters
* Hyperparameter tuning performed for improved accuracy and performance
* Exported final trained model as .pkl file for deployment
* Integrated model into Flask-based health prediction tool
* Included complete training notebook and dataset in repository
* Built for real-time health status prediction based on user inputs

## Project Setup
Clone the repository
```bash
git clone https://github.com/Tanmeiii/health-analysis-tool.git
```
Move into the project directory
```bash
cd health-analysis-tool
```
Run tool with flask server
```bash
python app.py
```

## Folder Structure
```bash
HEALTHANALYSISTOOL/
├── static/
│   └── style.css              # Frontend styling
│
├── templates/
│   └── index.html    
│  
├── assets/
│   └── dataset.csv     
│   └── health_analysis_rf.ipynb       
│
├── app.py                     # Flask application backend
├── scaler.pkl     
├── model.pkl                  # Trained Random Forest model
│
└── README.md                  # Project documentation
```

## Author
GitHub: https://github.com/Tanmeiii




