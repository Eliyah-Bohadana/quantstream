import json
import csv
import websocket

url = "wss://ws-feed.exchange.coinbase.com"
ws = websocket.create_connection(url)

subscribe = {
    "type": "subscribe",
    "product_ids": ["BTC-USD"],
    "channels": ["matches"],
}
ws.send(json.dumps(subscribe))

# open (or create) a file to append trades into
file = open("trades.csv", "a", newline="")
writer = csv.writer(file)
writer.writerow(["time", "side", "price", "size"])  # column headers

while True:
    message = ws.recv()
    data = json.loads(message)
    if data["type"] == "match":
        # YOUR TURN: write one row with the trade's fields,
        # in the SAME order as the headers above (time, side, price, size)
        writer.writerow([data['time'],data['side'],data['price'],data['size']])
        file.flush()  # force the write to disk right now
        print(f"{data['side']} {data['size']} BTC @ ${data['price']}")