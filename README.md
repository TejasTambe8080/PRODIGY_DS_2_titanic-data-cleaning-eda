# 🚢 Titanic Dataset – Data Cleaning & Exploratory Data Analysis (EDA)

This project focuses on performing **data cleaning** and **exploratory data analysis (EDA)** on the Titanic dataset to understand patterns, relationships, and trends that influenced passenger survival.

This task is completed as **Task-2** under the **Prodigy Infotech Data Science Internship**.

---

## 📊 Dataset Information

- **Dataset Name:** Titanic Dataset
- **Source:** Kaggle / Prodigy Infotech
- **File Used:** `train.csv`
- **Description:** Contains passenger information such as age, gender, class, fare, and survival status.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 🧹 Data Cleaning Steps

- Checked for missing values
- Filled missing `Age` values using median
- Filled missing `Embarked` values using mode
- Removed the `Cabin` column due to excessive missing data
- Removed duplicate records

---

## 📈 Exploratory Data Analysis (EDA)

The following visualizations were created:

1. **Survival Count of Passengers**
2. **Survival Distribution by Gender**
3. **Survival Rate by Passenger Class**
4. **Age Distribution of Titanic Passengers**
5. **Fare Distribution Based on Survival Status**
6. **Correlation Heatmap of Titanic Dataset**

---

## 🔍 Key Insights

- Female passengers had a higher survival rate than males
- Passengers traveling in 1st class had better survival chances
- Higher ticket fares were associated with increased survival
- Most passengers were between 20–40 years old
- Survival is influenced by class, fare, gender, and age

---

## 📁 Project Structure

Task_2_Titanic_EDA/
├── train.csv
├── task2_eda.py
├── README.md
└── screenshots/


---

## ▶️ How to Run the Project

1. Install required libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn
