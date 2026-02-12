import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
np.random.seed(42)

data = {
    "study_hours": np.random.randint(1, 10, 50),
    "sleep_hours": np.random.randint(4, 9, 50),
    "attendance": np.random.randint(60, 100, 50),
    "screen_time": np.random.randint(1, 8, 50),
    "exam_score": np.random.randint(40, 100, 50)
}

df = pd.DataFrame(data)
df.head()
df.info()
df.describe()
plt.figure()
sns.histplot(df['exam_score'], bins=10)
plt.title("Distribution of Exam Scores")
plt.show()
sns.boxplot(x=df['study_hours'])
plt.title("Study Hours Spread")
plt.show()
sns.scatterplot(x='study_hours', y='exam_score', data=df)
plt.title("Study Hours vs Exam Score")
plt.show()
sns.scatterplot(x='sleep_hours', y='exam_score', data=df)
plt.title("Sleep Hours vs Exam Score")
plt.show()
sns.scatterplot(x='screen_time', y='exam_score', data=df)
plt.title("Screen Time vs Exam Score")
plt.show()
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()
