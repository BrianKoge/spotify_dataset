import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# set the style for seaborn
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

        ### Data Loading and Cleaning ###
# Load the dataset
df = pd.read_csv('data/spotify_churn_dataset.csv')
print(df.head())

# checking data types and any missing values
print(df.info())
print(df.isnull().sum())
# clean the data by filling missing values or dropping values
df = df.dropna()
print(df.info())

      ###Basic data Analysis ###
# Descriptive statistics
print(df.describe())

# 'user_id', 'gender', 'age', 'country', 'subscription_type',
#        'listening_time', 'songs_played_per_day', 'skip_rate', 'device_type',
#        'ads_listened_per_week', 'offline_listening', 'is_churned'],
#       dtype='object' - the columns in the dataset

# group by most common subscription type and device type among churned users
churned_users = df[df['is_churned'] == 1]
print(churned_users['subscription_type'].value_counts())
print(churned_users['device_type'].value_counts())
print(churned_users['country'].value_counts())

# average listening time and songs played per day for churned vs non-churned users
print(df.groupby('is_churned')[['listening_time', 'songs_played_per_day']].mean())
print(df.groupby('is_churned')[['skip_rate', 'ads_listened_per_week']].mean())

      ### Data Visualization ###

# line chart showing average listening time by age group for churned vs non-churned users
df['age_group'] = pd.cut(df['age'], bins=[0, 18, 25, 35, 50, 100], labels=['<18', '18-24', '25-34', '35-49', '50+'])
age_listening = df.groupby(['age_group', 'is_churned'])['listening_time'].mean().unstack()
age_listening.plot(kind='line', marker='o')         
plt.title('Average Listening Time by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Average Listening Time (minutes)')
plt.legend(title='Churned', labels=['No', 'Yes'])
plt.show()

# bar chart showing subscription type distribution among churned users
plt.figure(figsize=(8,5))
sns.countplot(data=churned_users, x='subscription_type', order=churned_users['subscription_type'].value_counts().index)
plt.title('Subscription Type Distribution among Churned Users')
plt.xlabel('Subscription Type')
plt.ylabel('Count')
plt.show()

# histogram showing distribution of skip rate for churned vs non-churned users
plt.figure(figsize=(8,5))
sns.histplot(data=df, x='skip_rate', hue='is_churned', bins=30, kde=True, stat="density", common_norm=False)
plt.title('Distribution of Skip Rate by Churn Status')
plt.xlabel('Skip Rate')
plt.ylabel('Density')
plt.show()

#scatter plot showing relationship between songs played per day and listening time
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='songs_played_per_day', y='listening_time', hue='is_churned', alpha=0.6)
plt.title('Songs Played Per Day vs Listening Time')
plt.xlabel('Songs Played Per Day')
plt.ylabel('Listening Time (minutes)')
plt.legend(title='Churned', labels=['No', 'Yes'])
plt.show()

#error handling to handle any potential issues such as file not found or incorrect data types, missing data or incorrect data formats
try:
    df = pd.read_csv('data/spotify_churn_dataset.csv')
except FileNotFoundError:
    print("The file was not found. Please check the file path.")
except pd.errors.EmptyDataError:
    print("The file is empty. Please provide a valid dataset.")
except pd.errors.ParserError:
    print("Error parsing the file. Please check the file format.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
# Ensure correct data types
df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['listening_time'] = pd.to_numeric(df['listening_time'], errors='coerce')
df['songs_played_per_day'] = pd.to_numeric(df['songs_played_per_day'], errors='coerce')

# Drop rows with NaN values after conversion
df = df.dropna()
print(df.info())