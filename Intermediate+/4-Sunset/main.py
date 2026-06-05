import requests
from datetime import datetime

MY_LAT = 36.297640
MY_LONG = 59.605904

parameters = {
    "lat" : MY_LAT,
    "lng" : MY_LONG,
    "tzid" : "Asia/Tehran",
    "formatted" : 0
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]

time_now = datetime.now()
print(time_now.hour)
print(sunrise)
print(sunset)

