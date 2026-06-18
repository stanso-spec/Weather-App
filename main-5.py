import requests

api_key ="d1f484b0ffee4b43b0474125261806"
city = input("Enter city name: ")

url = f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

response = requests.get(url)
data = response.json()

print("Temperature:", data["current"]["temp_c"], "°C")
print("Humidity:", data["current"]["humidity"], "%")
print("Condition:", data["current"]["condition"]["text"])