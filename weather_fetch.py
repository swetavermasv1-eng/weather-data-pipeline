import json
from datetime import datetime
import requests  
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table("weather")

def get_weather_data(city):  
    api_url = "https://api.weatherapi.com/v1/current.json"
    params = {  
        "q": city,    
        "key": "47e1cf1d6fa84c2098a51955261903"
    }  
    
    response = requests.get(api_url, params=params)  
    
    print("CITY:", city)
    print("RESPONSE:", response.text)
    
    return response.json()
    

def lambda_handler(event, context):

    cities = ["Bangalore","Delhi","Mumbai","Chennai","Dehradun","Kochi","Kerala","Hyderabad"]

    for city in cities:
        data = get_weather_data(city)

        if not data or "current" not in data:
            print(f"Skipping {city}, error:", data)
            continue

        temp = data['current']['temp_c']
        wind_speed = data['current']['wind_mph']
        wind_dir = data['current']['wind_dir']
        pressure_mb = data['current']['pressure_mb']
        humidity = data['current']['humidity']

        print(city, temp, wind_speed, wind_dir, pressure_mb, humidity)

        current_timestamp = datetime.utcnow().isoformat()
        
        item = {
            'city': city,
            'time': str(current_timestamp),
            'temp': temp,
            'wind_speed': wind_speed,
            'wind_dir': wind_dir,
            'pressure_mb': pressure_mb,
            'humidity': humidity
        }

        item = json.loads(json.dumps(item), parse_float=Decimal)

        table.put_item(Item=item)