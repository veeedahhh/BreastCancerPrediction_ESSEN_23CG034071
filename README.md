# BreastCancerPrediction_ESSEN_23CG034071

🧠 Breast Cancer Prediction System
📌 Project Overview

This project is a Breast Cancer Prediction System developed using Machine Learning.
The system predicts whether a breast tumor is Benign or Malignant based on selected diagnostic features from the Breast Cancer Wisconsin (Diagnostic) Dataset.

⚠️ Disclaimer:
This application is strictly for educational purposes only and must not be used as a medical diagnostic tool.

🎯 Objectives

Build a supervised machine learning classification model

Perform proper data preprocessing and feature selection

Evaluate the model using standard classification metrics

Save and reload the trained model without retraining

Develop a Streamlit-based Web GUI for user interaction

Deploy the application online

📂 Dataset

Breast Cancer Wisconsin (Diagnostic) Dataset
Source: sklearn.datasets.load_breast_cancer

The dataset contains numeric features computed from digitized images of fine needle aspirate (FNA) of breast masses.

🧩 Selected Features

Five (5) input features were selected from the recommended list:

radius_mean

texture_mean

perimeter_mean

area_mean

smoothness_mean

🎯 Target Variable

Diagnosis

0 → Malignant

1 → Benign

⚙️ Machine Learning Model

Algorithm Used: Random Forest Classifier

Model Type: Supervised Classification

Feature Scaling: StandardScaler

🛠️ Data Preprocessing

The following preprocessing steps were performed:

Handling missing values (mean imputation – dataset had none)

Feature selection (restricted to approved features)

Target variable encoding

Feature scaling using StandardScaler

📊 Model Evaluation

The model was evaluated using the following metrics:

Accuracy

Precision

Recall

F1-score

These metrics ensure balanced performance evaluation for classification tasks.

💾 Model Persistence

The trained model was saved using Joblib

The feature scaler was also saved for reuse

The saved model was successfully reloaded and used for prediction without retraining

🌐 Web Application

The web interface was developed using Streamlit.

Features:

User-friendly input form (sidebar)

Real-time predictions

Clear result display (Benign or Malignant)

Educational disclaimer included

🚀 Deployment

The application is deployed using Streamlit Cloud.

📦 Requirements

All required dependencies are listed in requirements.txt.

Example:

streamlit
scikit-learn
pandas
numpy
joblib


👤 Author Information

Name: Davida Essen

Matric Number: 23CG034071

Course: Computer Science

🔗 Links

Live App:[Click here[]](https://breastcancerpredictionessen23cg034071-5kvd7blklvmwmvurchpkj2.streamlit.app/)

GitHub Repository: [Click here[]](https://github.com/veeedahhh/BreastCancerPrediction_ESSEN_23CG034071/)

✅ Conclusion

This project demonstrates the complete workflow of a machine learning system—from data preprocessing and model training to deployment using a modern web framework. It fulfills all academic and technical requirements specified for the Breast Cancer Prediction System project.

