import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.widgets import Button

sns.set_style("whitegrid")

df = pd.read_csv("train.csv")

# ---- Plot functions ----
def plot1():
    sns.countplot(x='Survived', data=df)
    plt.title("Survival Count")

def plot2():
    sns.countplot(x='Sex', hue='Survived', data=df)
    plt.title("Survival by Gender")

def plot3():
    sns.countplot(x='Pclass', hue='Survived', data=df)
    plt.title("Survival by Passenger Class")

def plot4():
    sns.histplot(df['Age'], bins=30, kde=True)
    plt.title("Age Distribution")

def plot5():
    sns.boxplot(x='Survived', y='Fare', data=df)
    plt.title("Fare vs Survival")

plots = [plot1, plot2, plot3, plot4, plot5]
current_plot = 0

# ---- Button action ----
def next_plot(event):
    global current_plot
    plt.clf()
    current_plot = (current_plot + 1) % len(plots)
    plots[current_plot]()
    plt.draw()

# ---- Initial plot ----
fig = plt.figure()
plots[current_plot]()

# ---- Add Button ----
ax_button = plt.axes([0.8, 0.02, 0.15, 0.06])
btn = Button(ax_button, 'Next ▶')
btn.on_clicked(next_plot)

plt.show()
