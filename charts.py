import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file (correct way)
file = "Assignment_day_7.xlsx"
df = pd.read_excel(file)

# Convert Date
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')

# Convert Profit to numeric
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')

# Handle NULL values
df = df.dropna(subset=['Segment', 'Country', 'Date', 'Profit'])

print("Cleaned Data\n", df.head())


# -------------------------------
# 1. Bar Plot (Profit by Segment)
# -------------------------------
segment_profit = df.groupby('Segment')['Profit'].sum()

plt.figure()
segment_profit.plot(kind='bar')
plt.title("Total Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Profit")
plt.show()


# -------------------------------
# 2. Pie Chart (Profit by Country)
# -------------------------------
country_profit = df.groupby('Country')['Profit'].sum()

plt.figure()
country_profit.plot(kind='pie', autopct='%1.1f%%')
plt.title("Profit Distribution by Country")
plt.ylabel("")
plt.show()


# -------------------------------
# 3. Line Plot (Profit over Time)
# -------------------------------
date_profit = df.groupby('Date')['Profit'].sum().sort_index()

plt.figure()
date_profit.plot(kind='line')
plt.title("Profit Over Time")
plt.xlabel("Date")
plt.ylabel("Profit")
plt.show()


# -------------------------------
# 4. Histogram (Profit Distribution)
# -------------------------------
plt.figure()
plt.hist(df['Profit'])
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.show()


# -------------------------------
# 5. Box Plot (Profit Spread)
# -------------------------------
plt.figure()
plt.boxplot(df['Profit'])
plt.title("Profit Box Plot")
plt.ylabel("Profit")
plt.show()