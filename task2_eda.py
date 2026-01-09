# ================================
# TASK 2: Data Cleaning & EDA
# Titanic Dataset
# ================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visualization style
sns.set_style("whitegrid")

# -------------------------------
# 1. Load Dataset
# -------------------------------
df = pd.read_csv("train.csv")

print("First 5 rows of the dataset:")
print(df.head())

# -------------------------------
# 2. Dataset Overview
# -------------------------------
print("\nDataset Shape:", df.shape)
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# -------------------------------
# 3. Data Cleaning
# -------------------------------

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing Age with median
df['Age'].fillna(df['Age'].median(), inplace=True)

# Fill missing Embarked with mode
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

# Drop Cabin column (too many missing values)
df.drop(columns=['Cabin'], inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# -------------------------------
# 4. Exploratory Data Analysis (EDA)
# -------------------------------

# 4.1 Survival Count
plt.figure()
sns.countplot(x='Survived', data=df)
plt.title("Survival Count")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.show()

# 4.2 Survival by Gender
plt.figure()
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# 4.3 Survival by Passenger Class
plt.figure()
sns.countplot(x='Pclass', hue='Survived', data=df)
plt.title("Survival by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# 4.4 Age Distribution
plt.figure()
sns.histplot(df['Age'], bins=30, kde=True)
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4.5 Fare vs Survival
plt.figure()
sns.boxplot(x='Survived', y='Fare', data=df)
plt.title("Fare vs Survival")
plt.xlabel("Survived")
plt.ylabel("Fare")
plt.tight_layout()
plt.show()

# 4.6 Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# -------------------------------
# 5. Key Observations
# -------------------------------
print("\nKey Observations:")
print("1. Females had a higher survival rate than males.")
print("2. Passengers in 1st class survived more than those in lower classes.")
print("3. Higher fare passengers had better survival chances.")
print("4. Most passengers were between 20 and 40 years old.")
print("5. Survival is correlated with passenger class, fare, and gender.")

print("\nEDA Completed Successfully ✅")
