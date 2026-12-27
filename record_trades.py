import json
import csv
import websocket
import os

url = "wss://ws-feed.exchange.coinbase.com"
ws = websocket.create_connection(url)

subscribe = {
    "type": "subscribe",
    "product_ids": ["BTC-USD"],
    "channels": ["matches"],
}
ws.send(json.dumps(subscribe))

# Check this BEFORE opening the file:
file_is_new = not os.path.exists("trades.csv")

file = open("trades.csv", "a", newline="")
writer = csv.writer(file)
if file_is_new:
    writer.writerow(["time", "side", "price", "size"])

while True:
    message = ws.recv()
    data = json.loads(message)
    if data["type"] == "match":
        # YOUR TURN: write one row with the trade's fields,
        # in the SAME order as the headers above (time, side, price, size)
        writer.writerow([data['time'],data['side'],data['price'],data['size']])
        file.flush()  # force the write to disk right now
        print(f"{data['side']} {data['size']} BTC @ ${data['price']}")