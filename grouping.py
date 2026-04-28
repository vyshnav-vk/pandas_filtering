import pandas as pd

# Load Excel file
file = r"D:\Sourcesys\pandas\Assignment day 7.xlsx"
raw = pd.read_excel(file, header=None)

# Fix header
df = raw.iloc[5:].copy()
df.columns = raw.iloc[4]
df = df.reset_index(drop=True)

# Remove empty column
df = df.drop(columns=[col for col in df.columns if pd.isna(col)])

# Convert date column
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

print("Original Data\n", df.head())


# 1. Group by Segment (sum of profit)
group_segment = df.groupby('Segment')['Profit'].sum()
print("\nGroup by Segment\n")
print(group_segment)


# 2. Group by Country (sum profit)
group_country = df.groupby('Country')['Profit'].sum()
print("\nGroup by Country\n")
print(group_country)


# 3. Group by Segment and Country
group_seg_country = df.groupby(['Segment','Country'])['Profit'].sum()
print("\nGroup by Segment & Country\n")
print(group_seg_country)


# 4. Average Profit per Segment
avg_profit = df.groupby('Segment')['Profit'].mean()
print("\nAverage Profit per Segment\n")
print(avg_profit)


# 5. Count entries per Segment
count_segment = df.groupby('Segment').size()
print("\nCount per Segment\n")
print(count_segment)


# 6. Max Profit per Country
max_profit = df.groupby('Country')['Profit'].max()
print("\nMax Profit per Country\n")
print(max_profit)


# 7. Multiple aggregation
multi_group = df.groupby('Segment')['Profit'].agg(['sum','mean','max','min'])
print("\nMultiple Aggregation\n")
print(multi_group)


# 8. Clean grouped table
clean_group = df.groupby(['Segment','Country'])['Profit'].sum().reset_index()
print("\nClean Grouped Output\n")
print(clean_group)