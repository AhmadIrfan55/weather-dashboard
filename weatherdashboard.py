import requests

api_key = "158026020b2700565ef0d36e2f1ee07d"
user_input = input("Enter city: ")
weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")
print(weather_data.json())