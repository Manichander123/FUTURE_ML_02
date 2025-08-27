import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
import numpy as np

# Load the data
try:
    df = pd.read_csv('Churn_Modelling.csv')
except FileNotFoundError:
    print("Error: The file 'Churn_Modelling.csv' was not found.")
    exit()

# Data Preprocessing
# Drop irrelevant columns as they do not provide value for the model
df_for_model = df.drop(columns=['RowNumber', 'CustomerId', 'Surname'])

# Identify categorical columns for encoding. 'Geography' and 'Gender' are encoded using one-hot encoding.
categorical_cols = ['Geography', 'Gender']
df_for_model = pd.get_dummies(df_for_model, columns=categorical_cols, drop_first=True)

# Define the target variable 'Exited' and the features
target = 'Exited'
features = [col for col in df_for_model.columns if col != target]

# Split the data into training and testing sets
X = df_for_model[features]
y = df_for_model[target]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Building and Evaluation
# Train the Random Forest model as it generally provides strong performance and feature importance
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)

# Get feature importance from the trained model
feature_importance = rf_model.feature_importances_
feature_names = X.columns
importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': feature_importance}).sort_values(by='Importance', ascending=False)

# Generate predictions and probabilities for the entire dataset
df['Predicted_Exited'] = rf_model.predict(df_for_model[features])
df['Churn_Probability'] = rf_model.predict_proba(df_for_model[features])[:, 1]

# Save the necessary data for the Power BI dashboard
dashboard_df = df.copy()
dashboard_df.to_csv('Bank_Churn_Dashboard_Data.csv', index=False)
importance_df.to_csv('Feature_Importance.csv', index=False)