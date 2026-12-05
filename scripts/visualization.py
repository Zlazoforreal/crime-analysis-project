import matplotlib.pyplot as plt

print("\nGenerating State-wise Crime Chart...")

top_states = state_crimes.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))

top_states.plot(kind="bar")

plt.title("Top 10 States with Highest Crimes")

plt.xlabel("State / UT")

plt.ylabel("Total IPC Crimes")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("top_10_states_crimes.png")

plt.show()

print("Chart saved successfully!")
print("\nGenerating Year-wise Crime Chart...")

year_crimes = df.groupby("YEAR")["TOTAL IPC CRIMES"].sum()

plt.figure(figsize=(12, 6))

year_crimes.sort_index().plot(kind="line", marker="o")

plt.title("Year-wise Crime Analysis")

plt.xlabel("Year")

plt.ylabel("Total IPC Crimes")

plt.grid(True)

plt.tight_layout()

plt.savefig("year_wise_crimes.png")

plt.show()

print("Year-wise Chart saved successfully!")
# Year-wise Crime Analysis

print("\nYear-wise Crime Analysis:")

# Exclude district records and use state total rows
year_data = df[df["DISTRICT"] == "ZZ TOTAL"]

# Calculate total crimes for each year
year_crimes = year_data.groupby("YEAR")["TOTAL IPC CRIMES"].sum()

print("\nTotal Crimes by Year:")
print(year_crimes.sort_index())

# Generate Year-wise Line Graph
plt.figure(figsize=(12, 6))

year_crimes.sort_index().plot(
    kind="line",
    marker="o"
)

plt.title("Year-wise Crime Analysis")
plt.xlabel("Year")
plt.ylabel("Total IPC Crimes")
plt.grid(True)
plt.tight_layout()

plt.savefig("year_wise_crimes.png")
plt.show()

print("Year-wise Chart saved successfully!")
# District-wise Crime Graph

print("\nGenerating District-wise Crime Chart...")

# Remove total rows to avoid double counting
district_data = df[
    ~df["DISTRICT"].astype(str).str.upper().str.contains("TOTAL", na=False)
].copy()

district_data["TOTAL IPC CRIMES"] = pd.to_numeric(
    district_data["TOTAL IPC CRIMES"], errors="coerce"
)

# Group district crimes by state and district
district_crimes = district_data.groupby(
    ["STATE/UT", "DISTRICT"]
)["TOTAL IPC CRIMES"].sum()

# Select top 10 districts
top_districts = district_crimes.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Districts with Highest Crimes:")
print(top_districts)

# Plot graph
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

labels = [
    f"{district} ({state})"
    for state, district in top_districts.index
]

plt.bar(labels, top_districts.values)

plt.title("Top 10 Districts with Highest Crimes")
plt.xlabel("District")
plt.ylabel("Total IPC Crimes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()
