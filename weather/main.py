import os
from dotenv import load_dotenv
import requests

load_dotenv()
API_KEY = os.getenv("WEA_API")
API_HOST = os.getenv("WEA_HOST")
if not API_KEY:
    raise ValueError(".env文件无该API")


def get_id(city_name):
    geo_url = f"https://{API_HOST}/geo/v2/city/lookup"
    params = {
        "key": API_KEY,
        "location": city_name,
        "number": 1
    }
    try:
        resp = requests.get(geo_url, params=params)
        data = resp.json()
        if data.get("code") == "200" and data.get("location"):
            location = data["location"][0]
            print(f"找到{city_name}的ID为{location['id']}")
            return location['id']
    except Exception as e:
        print(f"调用geo异常:{e}")
        return None

city = input("请输入需要查询天气的城市")
city_id = get_id(city)

url = f"https://{API_HOST}/v7/weather/now?location={city_id}&key={API_KEY}"
response = requests.get(url)
data = response.json()
if data['code'] == "200":
    now = data['now']
    upd_time = data['updateTime'][:-6].replace('T', ' ')
    temp = now['temp']
    feel_temp = now['feelsLike']
    weather = now['text']
    wind_dir = now['windDir']
    wind_scale = now['windScale']
    wind_spd = now['windSpeed']
    humidity = now['humidity']
    print("查询成功")
    print(f"更新时间为:{upd_time}")
    print(f"当前气温:{temp}℃ 体感气温:{feel_temp}℃")
    print(f"天气状况:{weather}")
    print(f"当前风向为:{wind_scale}级{wind_dir} 风速为:{wind_spd}km/h")
    print(f"当前湿度为:{humidity}%")
