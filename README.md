# 📊 Hotel Customer Churn Prediction & Business Intelligence Dashboard

This project predicts **hotel customer churn** and provides interactive **Business Intelligence dashboards** to help hotel management understand customer behavior, identify churn risks, and make data-driven decisions.

---

## 🚀 Project Overview

The goal of this project is to analyze hotel booking data, build a churn prediction model, and visualize key insights.  
The system includes:

- Customer churn prediction using machine learning  
- BI dashboard created with Python + HTML visualizations  
- Revenue, booking, and customer trend analytics  
- Actionable insights for customer retention  

---

## 🧠 Machine Learning Pipeline

1. **Data Loading & Preprocessing**
   - Handling missing values  
   - Encoding categorical data  
   - Feature scaling and transformation  

2. **Feature Engineering**
   - Stay duration, booking type  
   - Repeat guest patterns  
   - Cancellation behavior  

3. **Model Training**
   - Logistic Regression  
   - Random Forest  
   - XGBoost (optional)

4. **Model Evaluation**
   - Accuracy  
   - Precision & Recall  
   - ROC-AUC Score  
   - Confusion Matrix  

---

## 📁 Project Structure
```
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
```

---

## 📊 Dashboard Features

### ⭐ KPI Metrics
- Total customers  
- Churn rate  
- Revenue overview  
- Booking trends  

### 📈 Visualizations
- Heatmaps  
- Seasonal revenue trends  
- Room category revenue  
- Customer churn distribution  
- Correlation between booking behavior and churn  

---

## 🧰 Technologies Used

- **Python:** Pandas, NumPy, Matplotlib, scikit-learn  
- **HTML / CSS / JS** for dashboard  
- **JSON** for transferring analytical output  
- **VS Code + GitHub** for version control  

---

## 📂 Dataset Summary

Dataset includes:

- Booking channel  
- Lead time  
- ADR (Average Daily Rate)  
- Room type  
- Customer type (transient, group, etc.)  
- Special requests  
- Cancellation history  
- Reservation status  

---

## 📌 How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Hotel-churn-prediction-dashboard.git
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Generate dashboard data
```bash
python create_dashboard_data.py
```

### 4️⃣ Open the dashboard

Simply open:
```bash
index.html
```

---
### 🔮 Future Enhancements

- Web deployment (Flask / FastAPI)
- Real-time churn prediction
- Power BI / Tableau integration
- SHAP model explainability
- Customer segmentation module
