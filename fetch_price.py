import requests
url = "https://api.coinbase.com/v2/prices/BTC-USD/spot"
response = requests.get(url)
data = response.json()
###print(data)
print("BTC price: $" + data["data"]["amount"])