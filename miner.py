import time
import requests
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime, timezone

FIREBASE_URL = "https://hellcoin-a5db7-default-rtdb.firebaseio.com/live/miner.json"

block = 2058
balance = 2058.0

# --- Това е за Render - отваря порт, за да стане Live ---
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"HELLCOIN MINER LIVE")
    def log_message(self, format, *args):
        return

def run_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_server, daemon=True).start()
# --- Край на Render частта ---

print("HELLCOIN MINER STARTED - LIVE TO SITE")
print("Mining 1 block every 10 minutes...")

while True:
    balance += 1.0
    print(f"Mining block {block}...")
    print(f"Balance: {balance} HLC")
    payload = {
        "block": block,
        "balance": round(balance, 2),
        "status": "mining",
        "updatedAt": datetime.now(timezone.utc).isoformat()
    }
    try:
        r = requests.put(FIREBASE_URL, json=payload, timeout=10)
        print(f"SENT TO SITE: Block {block} - Status {r.status_code}")
    except Exception as e:
        print(f"ERROR SENDING: {e}")
    print("----------------------------------")
    block += 1
    time.sleep(600)