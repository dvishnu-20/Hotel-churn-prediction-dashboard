📊 Hotel Customer Churn Prediction & Business Intelligence Dashboard

This project focuses on predicting hotel customer churn and providing actionable insights using a Business Intelligence dashboard. The system combines machine learning models, data analytics, and interactive visualizations to help hotel management understand customer behavior, churn drivers, and retention strategies.

🚀 Project Overview

Customer churn is a major challenge for the hotel industry. By analyzing historical booking data and customer behavior, this project:

Predicts whether a customer is likely to churn

Identifies key factors influencing churn

Visualizes customer trends and KPIs

Helps stakeholders take data-driven decisions

Builds an interactive dashboard for executives and analysts

The goal is to support hotels in improving customer satisfaction, retention, and revenue.

🧠 Machine Learning Workflow

The ML pipeline includes:

Data Collection: Hotel booking and customer behavior dataset

Preprocessing: Handling missing values, encoding categories, scaling features

Feature Engineering: Stay duration, booking channels, cancellations, room type, etc.

Model Training: Algorithms such as Logistic Regression, Random Forest, XGBoost

Evaluation Metrics:

Accuracy

Precision & Recall

ROC-AUC

Confusion Matrix

Prediction Output: Churn probability for each customer

📁 Project Structure
├── chart_script.py
├── chart_script_1.py
├── chart_script_2.py
├── create_dashboard_data.py
├── dashboard_data.json
├── hotel_analytics.json
├── hotel_analytics_1.json
├── hotel_booking_data.csv
├── hotel_heatmap.png
├── room_revenue_chart.png
├── seasonal_revenue_chart.png
├── index.html
├── script.py
└── README.md

📊 Dashboard Features

The interactive BI dashboard provides:

⭐ Key Performance Indicators

Churn rate

Average stay duration

Revenue insights

Cancellation trends

📝 Visualizations

Customer churn prediction chart

Heatmaps showing correlation patterns

Seasonal and monthly revenue trends

Room type distribution

Customer behavior analytics

🖥 Technologies Used

Python (Pandas, NumPy, Matplotlib)

Machine Learning (scikit-learn)

HTML / JavaScript for dashboard visualization

JSON data for dynamic rendering

📂 Dataset Description

The dataset includes features like:

Booking channel

Lead time

Number of adults/children

Meal preference

Room type

Previous cancellations

Deposit type

Special requests

ADR (Average Daily Rate)

Customer type

Reservation status

🎯 Project Goals

Build an accurate churn prediction model

Empower decision makers through BI insights

Improve customer retention strategies

Provide a user-friendly, interactive dashboard

📌 How to Run the Project

Clone the repository:

git clone https://github.com/your-username/Hotel-churn-prediction-dashboard.git


Install required libraries:

pip install -r requirements.txt


Generate analytics and dashboard data:

python create_dashboard_data.py


Open the dashboard:

index.html

📈 Future Enhancements

Deploy the model as a web service

Add real-time data streaming

Integrate Power BI/Tableau dashboards

Build a customer segmentation module

Add interactive ML explainability tools (SHAP)
