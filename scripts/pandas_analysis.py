import pandas as pd

df = pd.read_csv("/home/chan/crime-analysis-project/data/Processed_Data/crimedataset.csv")

print(df.head())
print(df.shape)
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nTop 10 States with Highest Crimes:")
state_crimes = df.groupby("STATE/UT")["TOTAL IPC CRIMES"].sum()
print(state_crimes.sort_values(ascending=False).head(10))


print("\nTop 10 Years with Highest Crimes:")
year_crimes = df.groupby("YEAR")["TOTAL IPC CRIMES"].sum()
print(year_crimes.sort_values(ascending=False).head(10))


print("\nTop 10 Districts with Highest Crimes:")
district_crimes = df.groupby("DISTRICT")["TOTAL IPC CRIMES"].sum()
print(district_crimes.sort_values(ascending=False).head(10))
print("\nTop 10 Districts with Highest Crimes:")

district_data = df[df["DISTRICT"] != "ZZ TOTAL"]

district_crimes = district_data.groupby("DISTRICT")["TOTAL IPC CRIMES"].sum()

print(district_crimes.sort_values(ascending=False).head(10))
print("\nTotal Crimes Analysis:")

total_crimes = df[df["DISTRICT"] == "ZZ TOTAL"]["TOTAL IPC CRIMES"].sum()

print("Total Crimes in India:", total_crimes)
print("\nState-wise Crime Percentage:")

state_crimes = df.groupby("STATE/UT")["TOTAL IPC CRIMES"].sum()

total_crimes = state_crimes.sum()

state_percentage = (state_crimes / total_crimes) * 100

print(state_percentage.sort_values(ascending=False).head(10).round(2))
