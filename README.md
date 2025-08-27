# FUTURE_ML_02
# 📊 Churn Prediction System  

---

## 🔍 About the Task  
This project develops a **Churn Prediction System** to identify customers who are likely to discontinue a service.  
Churn prediction is critical for industries like **telecom, SaaS, and banking**, where retaining customers is more profitable than acquiring new ones.  

It combines **machine learning (Python)** with an **interactive Power BI dashboard** to deliver actionable business insights.  

---

## ✅ What I Did  
- 📂 Loaded and preprocessed customer data (`Churn_Modelling.csv`)  
- 🏗️ Dropped irrelevant columns (`RowNumber`, `CustomerId`, `Surname`)  
- 🔄 Encoded categorical variables (`Geography`, `Gender`) using one-hot encoding  
- ✂️ Split the dataset into **Training (80%)** and **Testing (20%)** sets  
- 🤖 Trained classification models:  
  - **Logistic Regression** *(baseline)*  
  - **Random Forest Classifier** *(final model used)*  
- 📊 Extracted **feature importance** to identify churn drivers  
- 📈 Evaluated models using **Accuracy, Precision, Recall, and Confusion Matrix**  
- 💾 Saved outputs for dashboard integration:  
  - `Bank_Churn_Dashboard_Data.csv`  
  - `Feature_Importance.csv`  

---

## 🎯 Skills Gained  
- 🧠 **Classification & Predictive Modeling**  
- 🧹 **Data Wrangling & Feature Engineering**  
- 📊 **Model Evaluation (Accuracy, Precision, Recall, Confusion Matrix)**  
- 📈 **Business Storytelling with Dashboards**  
- 📉 **Customer Churn Probability Analysis**  

---

## 🛠️ Tools & Technologies  
- **Python** – Data Analysis & Modeling  
- **Pandas, Scikit-learn, NumPy** – Data Preparation & ML  
- **Random Forest Classifier** – Final Model  
- **Power BI** – Dashboard & Insights  
- *(Optional)* **Streamlit** – Interactive Web App  

---

## 📁 Dataset References  
- 📱 [Telco Customer Churn Dataset (Kaggle)](https://www.kaggle.com/blastchar/telco-customer-churn)  
- 🏦 [Bank Customer Churn Dataset (Kaggle)](https://www.kaggle.com/adammaus/predicting-churn-for-bank-customers)  

*(This project uses **Bank Customer Churn dataset**)*  

---

## 📺 Learning Resource  
- 🔗 [Customer Churn Prediction using Machine Learning (YouTube)](https://www.youtube.com/results?search_query=customer+churn+prediction+machine+learning)  

---

## 🔑 Key Features  
✔ **Random Forest model** to predict churn probability per customer  
✔ **Logistic Regression** used as baseline  
✔ **Feature Importance Analysis** – Identify top churn drivers  
✔ **Customer-level Churn Probability** stored in CSV  
✔ **Power BI Dashboard** for business insights  
✔ *(Optional)* Streamlit UI for demo  

---

## 📊 Dashboard Preview  
📂 Download the full interactive dashboard here:  
➡️ **[Customer Churn Prediction & Analysis Dashboard.pbix](./Customer%20Churn%20Prediction%20%26%20Analysis%20Dashboard.pbix)**  

---

## 🚀 How to Use  

### 🔹 Run the Python Code  
```bash
# Clone the repository
git clone https://github.com/your-username/churn-prediction-system.git

# Install dependencies
pip install pandas scikit-learn numpy

# Run the script
python churn_prediction.py

It demonstrates machine learning, feature engineering, model evaluation, and Power BI dashboarding for real-world churn prediction.


## 📌 Internship Task Submission  

This project was completed as part of my **internship task on predictive analytics**.  
It demonstrates **machine learning, feature engineering, model evaluation, and dashboarding** for real-world churn prediction.  
