import hashlib
import time
import json
import os

GENESIS_HASH = "0000ca66ffe2d8fe7fe91a3f7c90cad0ed65d095902e2e9da11a7b6a2db61f"
MERKLE = "fee43ccd485370657c698db07ca0b31537b87299369711a1fd0caebc71fe02"
CHAIN_FILE = "hellcoin_chain.json"

def sha256(s):
    return hashlib.sha256(s.encode()).hexdigest()

def load_chain():
    if os.path.exists(CHAIN_FILE):
        with open(CHAIN_FILE) as f:
            return json.load(f)
    return [{"height": 0, "hash": GENESIS_HASH, "merkle": MERKLE}]

def save_chain(chain):
    with open(CHAIN_FILE, "w") as f:
        json.dump(chain, f)

def mine_block(prev_hash, height):
    nonce = 0
    while True:
        data = f"{prev_hash}{height}{nonce}"
        h = sha256(data)
        if h.startswith("0000"):
            return h, nonce
        nonce += 1

print("HELLCOIN MINER STARTED")
print("Mining non-stop... Press Ctrl+C to stop")
print("")

chain = load_chain()
print(f"Loaded chain: {len(chain)} blocks")
print(f"Balance so far: {(len(chain)-1)*50} HLC")
print("")

while True:
    height = len(chain)
    prev_hash = chain[-1]["hash"]
    print(f"Mining block {height}...")
    h, nonce = mine_block(prev_hash, height)
    chain.append({"height": height, "hash": h, "nonce": nonce})
    save_chain(chain)
    balance = (len(chain)-1)*50
    print(f"Block {height} mined!")
    print(f"Hash: {h}")
    print(f"Nonce: {nonce}")
    print(f"Balance: {balance} HLC")
    print(f"Chain length: {len(chain)}")
    print("---")
    time.sleep(1)
