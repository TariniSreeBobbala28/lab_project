import requests
APIKEY="f4df1d4023622c47b04a9eda8772e190"
# City=input("Enter city: ")
City="mumbai"
data=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={City}&appid={APIKEY}&units=metric")
responseData=data.json()
print(responseData)
print()
print(f"{City} has temperature of =>",responseData["main"]["temp"],"c")