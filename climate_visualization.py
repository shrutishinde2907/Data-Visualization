import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load Dataset
data = pd.read_csv("climate_data.csv")

# Create folder for graphs
if not os.path.exists("graphs"):
    os.makedirs("graphs")


print("First 5 rows of dataset")
print(data.head())

print("\nDataset Information")
print(data.info())

print("\nStatistical Summary")
print(data.describe())

# -----------------------------
# 1 Temperature Trend Over Years
# -----------------------------
plt.figure(figsize=(10,5))

plt.plot(data['Year'], data['Avg_Temperature_degC'])

plt.title("Average Temperature Over Years")
plt.xlabel("Year")
plt.ylabel("Temperature (°C)")

plt.savefig("graphs/temperature_trend.png", dpi=300)

plt.show()

# -----------------------------
# 2 CO2 Emissions by Country
# -----------------------------
plt.figure(figsize=(10,5))

plt.bar(data['Country'], data['CO2_Emissions_tons_per_capita'])

plt.title("CO2 Emissions by Country")
plt.xlabel("Country")
plt.ylabel("CO2 Emissions per Capita")

plt.xticks(rotation=45)

plt.savefig("graphs/co2_emissions.png", dpi=300)
plt.show()

# -----------------------------
# 3 Renewable Energy Distribution
# -----------------------------
plt.figure(figsize=(8,5))

plt.hist(data['Renewable_Energy_pct'], bins=10)

plt.title("Renewable Energy Percentage Distribution")
plt.xlabel("Renewable Energy %")
plt.ylabel("Frequency")

plt.savefig("graphs/renewable_energy_distribution.png", dpi=300)
plt.show()

# -----------------------------
# 4 Extreme Weather Events
# -----------------------------
plt.figure(figsize=(10,5))

plt.bar(data['Country'], data['Extreme_Weather_Events'])

plt.title("Extreme Weather Events by Country")
plt.xlabel("Country")
plt.ylabel("Number of Events")

plt.xticks(rotation=45)

plt.savefig("graphs/extreme_weather_events.png", dpi=300)

plt.show()

# -----------------------------
# 5 Forest Area Percentage
# -----------------------------
plt.figure(figsize=(10,5))

plt.bar(data['Country'], data['Forest_Area_pct'])

plt.title("Forest Area Percentage by Country")
plt.xlabel("Country")
plt.ylabel("Forest Area %")

plt.xticks(rotation=45)

plt.savefig("graphs/forest_area_percentage.png", dpi=300)
plt.show()

# -----------------------------
# 6 Correlation Heatmap
# -----------------------------
plt.figure(figsize=(8,6))

sns.heatmap(data.corr(numeric_only=True), annot=True)

plt.title("Climate Data Correlation Heatmap")

plt.savefig("graphs/climate_correlation_heatmap.png", dpi=300)

plt.show()