import pandas as pd

# Load Excel file (correct path)
file = r"D:\Sourcesys\pandas\Assignment day 7.xlsx"
raw = pd.read_excel(file, header=None)

# Fix header
df = raw.iloc[5:].copy()
df.columns = raw.iloc[4]
df = df.reset_index(drop=True)

# Remove empty column
df = df.drop(columns=[col for col in df.columns if pd.isna(col)])

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

print("Original Data:\n", df.head())


# Sorting
sorted_df = df.sort_values(
    by=['Segment', 'Country', 'Profit'],
    ascending=[True, True, True]
)
print("\nSorted by Segment, Country, Profit:\n", sorted_df)


profit_sorted = df.sort_values(by='Profit', ascending=False)
print("\nSorted by Profit Desc:\n", profit_sorted)


date_sorted = df.sort_values(by='Date', ascending=False)
print("\nSorted by Date:\n", date_sorted)


# Filtering
gov = df[df['Segment'] == 'Government']
print("\nGovernment Segment:\n", gov)


france = df[df['Country'] == 'France']
print("\nFrance Data:\n", france)


high_profit = df[df['Profit'] > 100000]
print("\nHigh Profit:\n", high_profit)


filtered = df[
    (df['Segment'] == 'Government') &
    (df['Profit'] > 100000)
]
print("\nGovernment + High Profit:\n", filtered)


date_filter = df[
    (df['Date'] >= '2021-01-01') &
    (df['Date'] <= '2021-06-30')
]
print("\nDate Filter:\n", date_filter)


# Final sorting
result = df.sort_values(
    by=['Segment', 'Country', 'Profit'],
    ascending=[True, True, True]
)

print("\nFinal Result:\n", result)