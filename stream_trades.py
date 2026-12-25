import json
import websocket

url = "wss://ws-feed.exchange.coinbase.com"

ws = websocket.create_connection(url)

subscribe = {
    "type": "subscribe",
    "product_ids": ["BTC-USD"],
    "channels": ["matches"],
}
ws.send(json.dumps(subscribe))

while True:
    message = ws.recv()
    data = json.loads(message)
    if data["type"] == "match":
        print(f"{data['side']} {data['size']} BTC @ ${data['price']}")