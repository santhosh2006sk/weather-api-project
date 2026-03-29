"""
Project: Weather API Integration System
"""

import requests
import json
import matplotlib.pyplot as plt

plt.ion()   # graph fix

while True:
    try:
        city = input("\nEnter city name (or 'exit'): ").strip()

        # ✅ STRONG EXIT FIX
        if city.lower() == "exit":
            print("Program ended")
            break

        if city == "":
            print("Please enter a valid city name")
            continue

        url = f"https://wttr.in/{city}?format=j1"

        response = requests.get(url)

        # ✅ Error handling
        if response.status_code != 200:
            print("API Error! Try again.")
            continue

        data = response.json()

        temp = data["current_condition"][0]["temp_C"]
        weather = data["current_condition"][0]["weatherDesc"][0]["value"]

        # ✅ Output
        print("\n------ Weather Report ------")
        print("City        :", city)
        print("Temperature :", temp, "°C")
        print("Condition   :", weather)
        print("----------------------------")

        # ✅ Save file
        result = {
            "city": city,
            "temperature": temp,
            "condition": weather
        }

        with open("weather_data.json", "a") as f:
            json.dump(result, f)
            f.write("\n")

        print("Data saved to weather_data.json")

        # ✅ Graph
        plt.figure()
        plt.bar([city], [int(temp)])
        plt.title("Temperature Chart")
        plt.xlabel("City")
        plt.ylabel("Temperature (°C)")
        plt.show(block=True)

    except KeyboardInterrupt:
        print("\nProgram force stopped")
        break

    except Exception as e:
        print("Error:", e)