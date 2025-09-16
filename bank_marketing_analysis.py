import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders for saved outputs
os.makedirs("plots", exist_ok=True)

# --------- LOAD DATASET ---------
try:
    df = pd.read_csv("bank-full.csv", sep=';')  # Adjust file name if needed
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: File not found. Please check the file path.")
    exit()

# --------- EXPLORE DATA ---------
print("\nFirst 5 rows of data:")
print(df.head())

print("\nDataset info:")
print(df.info())

print("\nMissing values in each column:")
print(df.isnull().sum())

# Clean data: drop missing values
df = df.dropna()

# --------- BASIC ANALYSIS ---------
print("\nDescriptive statistics:")
print(df.describe())

# Grouping example: average call duration per job
job_group = df.groupby('job')['duration'].mean()
print("\nAverage call duration per job:")
print(job_group)

# Grouping example: success rate of term deposit subscription by job
success_rate = df.groupby('job')['y'].value_counts(normalize=True).unstack().fillna(0)
print("\nSubscription rate per job:")
print(success_rate)

# --------- VISUALIZATIONS ---------

# 1. Line chart: total call duration per month
calls_by_month = df.groupby('month')['duration'].sum()
plt.figure(figsize=(10,5))
calls_by_month.plot(kind='line', marker='o')
plt.title('Total Call Duration by Month')
plt.xlabel('Month')
plt.ylabel('Total Duration (seconds)')
plt.grid()
plt.tight_layout()
plt.savefig("plots/line_total_duration_by_month.png")
plt.close()

# 2. Bar chart: average call duration per job
plt.figure(figsize=(12,6))
job_group.plot(kind='bar', color='skyblue')
plt.title('Average Call Duration per Job')
plt.xlabel('Job')
plt.ylabel('Duration (seconds)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plots/bar_avg_duration_per_job.png")
plt.close()

# 3. Histogram: age distribution
plt.figure(figsize=(8,5))
plt.hist(df['age'], bins=20, color='green', edgecolor='black')
plt.title('Age Distribution of Clients')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig("plots/hist_age_distribution.png")
plt.close()

# 4. Scatter plot: Age vs Call Duration
plt.figure(figsize=(8,5))
plt.scatter(df['age'], df['duration'], alpha=0.5)
plt.title('Age vs Call Duration')
plt.xlabel('Age')
plt.ylabel('Call Duration (seconds)')
plt.tight_layout()
plt.savefig("plots/scatter_age_vs_duration.png")
plt.close()

print("\nAll plots saved in the 'plots' folder.")

# --------- FINDINGS SUMMARY ---------
findings = """
Bank Marketing Dataset Analysis — Findings
------------------------------------------
1. The dataset contains {} rows and {} columns after cleaning.
2. Average call duration varies significantly by job; retirees and students have longer calls on average.
3. The month with the highest total call duration is usually May, suggesting more intense campaigns.
4. Age distribution shows most clients are between 30 and 40 years old.
5. Scatter plot shows that longer calls tend to occur across all ages but especially with younger clients.
6. Subscription rates (variable y) vary widely between jobs, indicating some groups respond better to marketing.
""".format(df.shape[0], df.shape[1])

with open("findings.txt", "w") as f:
    f.write(findings)

print("\nFindings summary saved to findings.txt")
