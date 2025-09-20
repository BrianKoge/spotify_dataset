# Spotify Churn Analysis  

This project performs **exploratory data analysis (EDA)** and **visualizations** on a Spotify churn dataset. The goal is to understand user behavior and identify factors related to churn (users leaving the platform).  

---

## 📦 Libraries Used
- **pandas** – for data manipulation and cleaning  
- **numpy** – for numerical operations  
- **matplotlib** – for plotting graphs  
- **seaborn** – for statistical data visualizations  

---

## 🔧 Features
1. **Data Loading & Cleaning**  
   - Reads dataset (`spotify_churn_dataset.csv`)  
   - Checks data types and missing values  
   - Handles missing/invalid data by dropping or converting values  

2. **Basic Data Analysis**  
   - Descriptive statistics (mean, std, min, max, etc.)  
   - Identifies most common subscription type, device type, and country among churned users  
   - Compares average listening time, songs played per day, skip rate, and ads listened per week between churned and non-churned users  

3. **Data Visualization**  
   - **Line chart**: Average listening time by age group (churned vs non-churned)  
   - **Bar chart**: Subscription type distribution among churned users  
   - **Histogram**: Distribution of skip rates by churn status  
   - **Scatter plot**: Relationship between songs played per day and listening time  

4. **Error Handling**  
   - Handles missing files, empty datasets, parsing errors, and unexpected errors  
   - Ensures correct data types for numeric columns  

---

## 📂 Dataset
- File: `data/spotify_churn_dataset.csv`  
- Example columns:  
  - `user_id`, `gender`, `age`, `country`, `subscription_type`  
  - `listening_time`, `songs_played_per_day`, `skip_rate`, `device_type`  
  - `ads_listened_per_week`, `offline_listening`, `is_churned`  

---

## ▶️ How to Run
1. Clone the repository  
2. Install dependencies:  
   ```bash
   pip install pandas numpy matplotlib seaborn
3. Place spotify_churn_dataset.csv in the data/ folder
4. run the Script
    ```bash
    python analysis.py
