import json
import websocket
import sqlite3


url = "wss://ws-feed.exchange.coinbase.com"
ws = websocket.create_connection(url)

subscribe = {
    "type": "subscribe",
    "product_ids": ["BTC-USD"],
    "channels": ["matches"],
}
ws.send(json.dumps(subscribe))

conn = sqlite3.connect("trades.db")
# Check this BEFORE opening the file:
cursor = conn.cursor()


while True:
    message = ws.recv()
    data = json.loads(message)
    if data["type"] == "match":
        # YOUR TURN: write one row with the trade's fields,
        # in the SAME order as the headers above (time, side, price, size)
        cursor.execute("INSERT INTO trades (time, side, price, size) VALUES (?, ?, ?,?)",(data["time"], data['side'], data['price'], data['size']))
        conn.commit()
        print(f"{data['side']} {data['size']} BTC @ ${data['price']}")