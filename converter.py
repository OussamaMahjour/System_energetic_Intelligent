import pandas as pd

# 1. Load your SAM export
df = pd.read_csv('hours_power.csv')

# 2. Convert the date column to datetime
df['Time stamp'] = pd.to_datetime(
    df['Time stamp'],
    format='%b %d, %I:%M %p'
)

# 3. Add the year (SAM usually exports without it)
df['Time stamp'] = df['Time stamp'].apply(lambda x: x.replace(year=2024))

# 4. Convert datetime to Unix timestamp (seconds)
df['timestamp'] = df['Time stamp'].astype('int64') // 10**9

# (Optional) Drop the original datetime column if not needed
# df.drop(columns=['Time stamp'], inplace=True)

# 5. Save the clean version
df.to_csv('sam_clean.csv', index=False)

print("File 'sam_clean.csv' is ready with timestamps!")
