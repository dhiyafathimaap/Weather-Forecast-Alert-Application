import requests
import os
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")

# List of cities
cities = ["Delhi", "Mumbai", "Kochi", "Chennai", "Bangalore"]

# Empty lists to store data
city_names = []
temperatures = []
humidities = []
conditions = []

print("\n====== WEATHER FORECAST REPORT ======\n")

for city in cities:

    # API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:

            # Extract data
            city_name = data["name"]
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]

            # Store data
            city_names.append(city_name)
            temperatures.append(temperature)
            humidities.append(humidity)
            conditions.append(weather)

            # Print report
            print(f"City: {city_name}")
            print(f"Temperature: {temperature} °C")
            print(f"Humidity: {humidity}%")
            print(f"Condition: {weather}")

            # Alerts
            print("Alerts:")

            alert_found = False

            if temperature > 35:
                print("⚠ High Temperature Alert!")
                alert_found = True

            if humidity > 80:
                print("⚠ High Humidity Alert!")
                alert_found = True

            if "rain" in weather.lower():
                print("⚠ Rain Alert!")
                alert_found = True

            if "storm" in weather.lower():
                print("⚠ Storm Warning!")
                alert_found = True

            if not alert_found:
                print("✅ Normal weather conditions.")

            print("\n-----------------------------\n")

        else:
            print(f"Error fetching data for {city}")

    except Exception as e:
        print(f"Something went wrong for {city}: {e}")

# Create DataFrame
weather_df = pd.DataFrame({
    "City": city_names,
    "Temperature": temperatures,
    "Humidity": humidities,
    "Condition": conditions
})

# Save CSV report
report_path = "reports/multi_city_weather_report.csv"
weather_df.to_csv(report_path, index=False)

print(f"✅ Multi-city weather report saved to: {report_path}")

# Create temperature chart
plt.figure(figsize=(8, 5))
plt.bar(city_names, temperatures)

plt.title("Temperature Comparison of Cities")
plt.xlabel("Cities")
plt.ylabel("Temperature (°C)")

# Save chart
chart_path = "outputs/multi_city_weather_chart.png"
plt.savefig(chart_path)

print(f"📊 Weather comparison chart saved to: {chart_path}")

# Show chart
plt.show()