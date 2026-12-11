import hashlib
import json
import random
import string

def make_address():
    rand = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(33))
    h = hashlib.sha256(rand.encode()).hexdigest()
    return "H" + h[:33]

address = make_address()

wallet = {
    "coin": "HELLCOIN",
    "symbol": "HLC",
    "address": address,
    "balance": 350
}

with open("wallet.json", "w") as f:
    json.dump(wallet, f, indent=2)

print("HELLCOIN WALLET CREATED")
print(f"Your address: {address}")
print(f"Balance: 350 HLC")
print("Saved to wallet.json - DO NOT SHARE THIS FILE")
