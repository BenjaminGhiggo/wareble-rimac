"""
Smartwatch Data Analysis
-------------------------
Analyzing smartwatch fitness data to understand health patterns and activity levels.

Dataset: Fitbit tracker data from 30 users (03.12.2016-05.12.2016)
Includes minute-level output for physical activity, heart rate, and sleep monitoring.
"""

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

# Read Data
data = pd.read_csv("mturkfitbit_export_4.12.16-5.12.16/Fitabase Data 4.12.16-5.12.16/dailyActivity_merged.csv")

print("=== First rows of the dataset ===")
print(data.head())

# Check for null values
print("\n=== Null Values ===")
print(data.isnull().sum())

# Dataset information
print("\n=== Dataset Info ===")
print(data.info())

# Changing datatype of ActivityDate
data["ActivityDate"] = pd.to_datetime(data["ActivityDate"],
                                      format="%m/%d/%Y")
print("\n=== Dataset Info (after date conversion) ===")
print(data.info())

# Combine all activity minutes columns as total minutes
data["TotalMinutes"] = data["VeryActiveMinutes"] + data["FairlyActiveMinutes"] + data["LightlyActiveMinutes"] + data["SedentaryMinutes"]
print("\n=== Sample of Total Minutes ===")
print(data["TotalMinutes"].sample(5))

# Descriptive statistics
print("\n=== Descriptive Statistics ===")
print(data.describe())

# Analyze the Calories
# Relationship between calories burned and total steps walked in a day
print("\n=== Analyzing Relationship: Calories vs Total Steps ===")
figure = px.scatter(data_frame=data, x="Calories",
                    y="TotalSteps", size="VeryActiveMinutes",
                    trendline="ols",
                    title="Relationship between Calories & Total Steps")
figure.write_html("calories_vs_steps.html")
print("Chart saved as: calories_vs_steps.html")

# Average total number of active minutes in a day
print("\n=== Average Active Minutes Distribution ===")
label = ["Very Active Minutes", "Fairly Active Minutes",
         "Lightly Active Minutes", "Inactive Minutes"]
counts = data[["VeryActiveMinutes", "FairlyActiveMinutes",
               "LightlyActiveMinutes", "SedentaryMinutes"]].mean()
colors = ['gold','lightgreen', "pink", "blue"]

fig = go.Figure(data=[go.Pie(labels=label, values=counts)])
fig.update_layout(title_text='Total Active Minutes')
fig.update_traces(hoverinfo='label+percent', textinfo='value', textfont_size=30,
                  marker=dict(colors=colors, line=dict(color='black', width=3)))
fig.write_html("active_minutes_distribution.html")
print("Chart saved as: active_minutes_distribution.html")

# Print observations
print("\nChart observations:")
print(f"- Sedentary Minutes: {counts['SedentaryMinutes']:.2f} minutes")
print(f"- Lightly Active Minutes: {counts['LightlyActiveMinutes']:.2f} minutes")
print(f"- Fairly Active Minutes: {counts['FairlyActiveMinutes']:.2f} minutes")
print(f"- Very Active Minutes: {counts['VeryActiveMinutes']:.2f} minutes")

# Add Day column (weekday name)
data["Day"] = data["ActivityDate"].dt.day_name()
print("\n=== Sample of Day column ===")
print(data["Day"].head())

# Activity levels on each day of the week
print("\n=== Activity Levels by Day of Week ===")
fig = go.Figure()
fig.add_trace(go.Bar(
    x=data["Day"],
    y=data["VeryActiveMinutes"],
    name='Very Active',
    marker_color='purple'
))
fig.add_trace(go.Bar(
    x=data["Day"],
    y=data["FairlyActiveMinutes"],
    name='Fairly Active',
    marker_color='green'
))
fig.add_trace(go.Bar(
    x=data["Day"],
    y=data["LightlyActiveMinutes"],
    name='Lightly Active',
    marker_color='pink'
))
fig.update_layout(barmode='group', xaxis_tickangle=-45)
fig.write_html("activity_levels_by_day.html")
print("Chart saved as: activity_levels_by_day.html")

# Inactive minutes on each day of the week
print("\n=== Inactive Minutes Daily ===")
day = data["Day"].value_counts()
label = day.index
counts = data["SedentaryMinutes"]
colors = ['gold','lightgreen', "pink", "blue", "skyblue", "cyan", "orange"]

fig = go.Figure(data=[go.Pie(labels=label, values=counts)])
fig.update_layout(title_text='Inactive Minutes Daily')
fig.update_traces(hoverinfo='label+percent', textinfo='value', textfont_size=30,
                  marker=dict(colors=colors, line=dict(color='black', width=3)))
fig.write_html("inactive_minutes_daily.html")
print("Chart saved as: inactive_minutes_daily.html")

# Calories burned on each day of the week
print("\n=== Calories Burned Daily ===")
calories = data["Day"].value_counts()
label = calories.index
counts = data["Calories"]
colors = ['gold','lightgreen', "pink", "blue", "skyblue", "cyan", "orange"]

fig = go.Figure(data=[go.Pie(labels=label, values=counts)])
fig.update_layout(title_text='Calories Burned Daily')
fig.update_traces(hoverinfo='label+percent', textinfo='value', textfont_size=30,
                  marker=dict(colors=colors, line=dict(color='black', width=3)))
fig.write_html("calories_burned_daily.html")
print("Chart saved as: calories_burned_daily.html")

print("\n=== Analysis Complete ===")
print("All visualizations have been saved as HTML files.")
print("\nKey Findings:")
print("- Linear relationship between total steps and calories burned")
print("- Majority of time spent in sedentary/inactive minutes")
print("- Activity levels vary significantly by day of the week")
