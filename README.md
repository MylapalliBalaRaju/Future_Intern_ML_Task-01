# 📈 Sales & Demand Forecasting using Machine Learning

## 🔍 Project Overview
Sales forecasting plays a crucial role in business decision-making. Accurate forecasts help organizations manage inventory, plan staffing, optimize cash flow, and avoid losses due to overstocking or understocking.

In this project, a **Sales/Demand Forecasting System** is built using historical sales data and Machine Learning.  
The goal is not only to predict future sales but also to **present insights in a business-friendly and interpretable way**.

---

## 🎯 Objectives
- Predict future monthly sales based on historical data  
- Understand sales trends over time  
- Apply Machine Learning to a real-world business scenario  
- Visualize forecasts for non-technical stakeholders  

---

## 🛠️ Tools & Technologies Used

### Programming & Development
- Python
- VS Code

### Libraries
- Pandas – data manipulation and aggregation  
- Matplotlib – data visualization  
- Scikit-learn – machine learning model and evaluation  

---

## 📊 Dataset Description
The dataset (`sales.csv`) contains historical sales records with at least the following columns:
- **Order Date** – date of the transaction  
- **Sales** – sales value  

The data is aggregated on a **monthly basis** to identify long-term trends.

---

## 🔁 Project Workflow

### 1️⃣ Data Cleaning & Preparation
- Converted `Order Date` into datetime format  
- Sorted records chronologically  
- Aggregated daily sales into monthly sales  

---

### 2️⃣ Feature Engineering
Created time-based features:
- **Month**
- **Year**

These features help the model learn seasonal and long-term trends.

---

### 3️⃣ Model Building
- Used **Linear Regression** to model the relationship between time and sales  
- Split the data into **80% training** and **20% testing** sets  

---

### 4️⃣ Model Evaluation
- Evaluated the model using **Mean Absolute Error (MAE)**  
- MAE provides an easy-to-understand measure of prediction error  

---

### 5️⃣ Forecasting
- Predicted sales for the **next 6 months**  
- Generated future dates and applied the trained model  

---

### 6️⃣ Visualization
- Plotted historical monthly sales  
- Displayed future sales forecasts using a dashed line  
- The visualization is designed to be easily understood by business users  

---

## 📈 Results & Insights
- The model captures overall sales trends over time  
- Forecasts provide a clear estimate of expected future demand  
- These insights help businesses make informed planning decisions  

---

## 💼 Business Use Case
This forecasting system can help businesses:
- Plan inventory efficiently  
- Prepare staffing requirements  
- Improve financial planning  
- Reduce uncertainty in demand  

It is suitable for presentation to:
- Store Owners  
- Startup Founders  
- Business Managers  

---

## ▶️ How to Run the Project

```bash
# Install required libraries
pip install pandas matplotlib scikit-learn

# Run the script
python sales_forecast.py
