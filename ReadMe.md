🎬 YouTube Monetization Modeler
Predict Revenue • Analyze Performance • Understand Key Monetization Drivers
📌 Project Overview

The YouTube Monetization Modeler is a complete end-to-end machine learning project that predicts YouTube Ad Revenue based on video performance metrics such as:

Views, Likes, Comments

Watch Time & Retention

Subscribers

Category, Country, and Device

Engagement-based engineered features

This project includes data preprocessing, EDA, feature engineering, model comparison, best-model saving, and a fully interactive Streamlit dashboard.

📁 Folder Structure
Content_Monetization_Modeler/
│
├── venv/                               # Virtual environment  
├── best_youtube_model.pkl              # Final selected ML model (best among 5)  
├── Content_Monetization_Modeler.ipynb  # Notebook: EDA, feature engineering, training  
├── Dashboard.py                        # Streamlit web application  
├── youtube_ad_revenue_dataset.csv      # Original dataset  
└── Youtube_Revenue_Insights.pdf        # Final insights & interpretation report  

🚀 Key Features
🧠 Machine Learning

Data preprocessing & cleaning

Feature engineering (engagement metrics, retention, efficiency, ratios)

Training 5 models:

Linear Regression

Ridge Regression

Random Forest

Gradient Boosting

HistGradientBoosting

Automatic best model selection

Model saved as best_youtube_model.pkl

📊 Streamlit Dashboard

User input form for predicting YouTube revenue

Feature importance visualization

Prediction history with download

Revenue insights from user predictions

Clean & attractive UI

📘 Insights & Interpretation

Delivered as a detailed PDF (Youtube_Revenue_Insights.pdf) containing:

Top revenue drivers

Behavioral patterns observed in dataset

Model interpretation

Practical recommendations for creators

🛠 Technologies Used
Category	Tools
Language	Python 3.10
ML	scikit-learn, numpy, pandas
Visualization	plotly
Deployment UI	Streamlit
File Export	openpyxl
📥 Dataset

File: youtube_ad_revenue_dataset.csv
Contains video-level performance metrics such as:

views

likes

comments

watch_time_minutes

video_length_minutes

subscribers

category

device

country

ad_revenue_usd (target)

🔧 Installation
1️⃣ Create Virtual Environment
python -m venv venv

2️⃣ Activate Environment

Windows

venv\Scripts\activate

3️⃣ Install Requirements
pip install streamlit pandas numpy scikit-learn plotly openpyxl

▶️ Running the Streamlit App

In the project folder:

streamlit run Dashboard.py


This will open the dashboard in your browser at:

http://localhost:8501/

📈 How It Works (Workflow)
1. Data Loading (Notebook)

Load CSV dataset

Check missing values

Perform EDA

Understand correlations

2. Feature Engineering

Engagement Rate = (likes + comments) / views

Watch Time per View

Views vs Subscribers ratio

etc.

3. Model Training & Selection

Train 5 models

Compare R², RMSE, MAE

Choose best model

Save as best_youtube_model.pkl

4. Streamlit Dashboard

Load saved model

Run predictions

Display top feature importance

Show insights based on user inputs

5. Insights Report

Youtube_Revenue_Insights.pdf provides a full interpretation of dataset, model behavior, revenue factors.

📝 Example Prediction Outputs

Revenue Estimate (USD)

Prediction History Table

Excel Report Download

Insights & Recommendations

⭐ Final Notes

This project is built to help creators and analysts understand:

What drives YouTube monetization

How engagement impacts revenue

How watch time boosts algorithm reach

How different video attributes influence earnings

The model predicts revenue realistically based on your dataset’s learned patterns.

👤 Author

Seenivasan D
YouTube Monetization Modeler – ML & Streamlit Project