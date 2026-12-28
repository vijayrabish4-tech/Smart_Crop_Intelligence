
# 🌱 Smart Crop Intelligence AI

## 📌 Project Overview
Smart Crop Intelligence AI is a Machine Learning based web application that predicts suitable crops based on soil nutrients and environmental conditions.

The system uses a Random Forest Classifier and Streamlit to provide crop predictions through an interactive dashboard.

## 🎯 Objectives
- Predict suitable crops using Machine Learning.
- Analyze soil nutrients and environmental conditions.
- Display crop information.
- Visualize model performance.
- Generate downloadable PDF prediction reports.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- ReportLab

## ✨ Features
1. Crop Prediction
2. Crop Information
3. Prediction History
4. Model Performance Dashboard
5. Confusion Matrix Visualization
6. Feature Importance Graph
7. PDF Report Download
8. CSV History Download

## 🖥️ Application Dashboard

![Smart Crop Intelligence Dashboard](images/dashboard.png)
## 📂 Project Structure

```text
Smart_Crop_Intelligence/
│
├── dataset/
│   ├── crop_data.csv
│   └── cleaned_crop_data.csv
│
├── models/
│   └── crop_model.pkl
│
├── images/
│   ├── confusion_matrix.png
│   └── feature_importance.png
│
├── notebooks/
│
├── src/
│   ├── data_preprocessing.py
│   ├── model_training.py
│   ├── prediction.py
│   ├── data_analysis.py
│   ├── crop_information.py
│   └── pdf_report.py
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder
```bash
cd Smart_Crop_Intelligence
```

### 3. Create Virtual Environment
```bash
python -m venv venv
```

### 4. Activate Virtual Environment
```bash
venv\Scripts\activate
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

### 6. Run the Application
```bash
python -m streamlit run app.py
```

## 🌾 Supported Crops
- Rice
- Wheat
- Maize
- Cotton
- Sugarcane

## 📊 Machine Learning Algorithm
Random Forest Classifier

## ⚠️ Disclaimer
This project is an academic prototype developed using a small sample dataset for learning and demonstration purposes. Predictions are not validated for real-world agricultural decisions.

## 👨‍💻 Developed By
Computer Science and Engineering Students

## 🚀 Future Enhancements

- Integration with real-time weather APIs.
- Soil sensor data integration using IoT.
- Support for more crop varieties.
- Advanced Machine Learning models.
- Multilingual user interface.
- Real-time agricultural recommendations.

## 🎓 Project Type
Academic Mini Project

## 📌 Project Status
Completed - Working Prototype
