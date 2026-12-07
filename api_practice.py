
import requests


url="https://api.open-meteo.com/v1/forecast"
params={
    "latitude": 36.9,
    "longitude": 116.4,
    "current_weather": True,
}
try:    
    response=requests.get(url, params=params,timeout=10)
    response.raise_for_status()  # 检查请求是否成功
    print("状态码：",response.status_code)
    data=response.json()
    print("返回数据：",data)
    temp=data["current_weather"]["temperature"]
except requests.exceptions.RequestException as e:
    print("请求失败：", e) 
except KeyError as e:
    print("数据解析失败，缺少键：", e)