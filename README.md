# 🌾 Crop Production Prediction using Machine Learning

## 📌 Project Overview

The **Crop Production Prediction System** is a Machine Learning project that predicts agricultural production based on historical data.
This system analyzes crop production records and trains a machine learning model to estimate future production values.

The goal of this project is to help understand agricultural trends and demonstrate how machine learning can be applied to real-world datasets.

---

## 🎯 Objectives

* Analyze historical agricultural production data
* Clean and preprocess the dataset
* Train a Machine Learning model
* Predict crop production for a given crop and year
* Demonstrate a complete ML workflow

---

## 📂 Dataset

The dataset used in this project contains agricultural production statistics.

Dataset features include:

* **Particulars** – Crop name / category
* **Frequency** – Data collection frequency
* **Unit** – Measurement unit
* **Year** – Production year
* **Production** – Crop production value

Original dataset size:

* **Rows:** 429
* **Columns:** 25

After transformation:

* **Rows:** 4272
* **Columns:** 5

---

## ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Joblib

---

## 🧠 Machine Learning Model

The model used in this project:

**Random Forest Regressor**

Why Random Forest?

* Handles non-linear data well
* Good performance on tabular datasets
* Reduces overfitting compared to single decision trees

Model Accuracy:

```
0.96 (96%)
```

---

## 📊 Project Workflow

```
Dataset
   ↓
Data Analysis (EDA)
   ↓
Data Preprocessing
   ↓
Data Transformation
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Prediction
```

---

## 📁 Project Structure

```
ML-Crop-Prediction
│
├── dataset
│   └── produce.csv
│
├── notebooks
│   └── data_analysis.py
│
├── src
│   ├── preprocessing.py
│   ├── train.py
│   └── predict.py
│
├── models
│   └── crop_model.pkl
│
└── README.md
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/ML-Crop-Prediction.git
cd ML-Crop-Prediction
```

---

### 2️⃣ Install Dependencies

```
pip install pandas numpy matplotlib seaborn scikit-learn joblib
```

---

### 3️⃣ Train the Model

```
python src/train.py
```

---

### 4️⃣ Run Prediction

```
python src/predict.py
```

Example:

```
Enter Crop Name: Rice
Enter Year: 2012

Predicted Production: 68733
```

---

## 📈 Example Output

The system predicts crop production based on historical patterns learned by the machine learning model.

Example:

| Crop | Year | Predicted Production |
| ---- | ---- | -------------------- |
| Rice | 2012 | 68733                |

---

## 🚀 Future Improvements

* Add a Flask web application
* Create a production dashboard
* Use deep learning models
* Deploy the project online

---

## 👨‍💻 Author

**Udbodh Solanki**

Machine Learning Internship Project

---

## 📜 License

This project is created for educational and research purposes.
