import time
import requests
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime, timezone

FIREBASE_URL = "https://hellcoin-a5db7-default-rtdb.firebaseio.com/live/miner.json"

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

# Възстановяване на последния блок и баланс
print("LOADING HELLCOIN DATA...", flush=True)

try:
    response = requests.get(FIREBASE_URL, timeout=15)
    response.raise_for_status()
    saved = response.json()

    if saved is not None:
        block = int(saved["block"]) + 1
        balance = float(saved["balance"])
        print(f"RESTORED BLOCK: {block - 1}", flush=True)
        print(f"RESTORED BALANCE: {balance} HLC", flush=True)
    else:
        block = 2058
        balance = 2058.0
        print("NEW MINER STARTED", flush=True)

except Exception as e:
    print(f"ERROR LOADING DATA: {e}", flush=True)
    raise SystemExit("Miner stopped to prevent resetting progress.")

print("HELLCOIN MINER STARTED - LIVE TO SITE", flush=True)

while True:
    balance += 1.0

    print(f"Mining block {block}...", flush=True)
    print(f"Balance: {balance} HLC", flush=True)

    payload = {
        "block": block,
        "balance": round(balance, 2),
        "status": "mining",
        "updatedAt": datetime.now(timezone.utc).isoformat()
    }

    try:
        r = requests.put(FIREBASE_URL, json=payload, timeout=15)
        r.raise_for_status()
        print(f"SENT TO SITE: Block {block} - Status {r.status_code}", flush=True)

    except Exception as e:
        print(f"ERROR SENDING: {e}", flush=True)

    print("----------------------------------", flush=True)

    block += 1
    time.sleep(600)