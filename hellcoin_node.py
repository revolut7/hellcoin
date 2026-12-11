import hashlib, time

GENESIS_HASH = "0000ca66ffe2d8fe7fe91a3f7c90cad0ed65d095902e2e9da11a7b6a2db61f"
MERKLE_ROOT = "fee43ccd485370657c698db07ca0b31537b87299369711a1fd0caebc71fe02"
GENESIS_TIME = 1797072000
GENESIS_NONCE = 47813

def sha256d(x):
    return hashlib.sha256(hashlib.sha256(x.encode()).digest()).hexdigest()

class Block:
    def __init__(self, index, prev_hash, data, timestamp):
        self.index = index
        self.prev_hash = prev_hash
        self.data = data
        self.timestamp = timestamp
        self.nonce = 0
        self.hash = self.mine()
    def mine(self):
        while True:
            text = str(self.index) + self.prev_hash + str(self.data) + str(self.timestamp) + str(self.nonce)
            h = sha256d(text)
            if h.startswith("0000"):
                return h
            self.nonce += 1

chain = []
genesis = Block(0, "0"*64, "HELLCOIN 12 Dec 2026 - Born in Bulgaria | Reward 50 HLC", GENESIS_TIME)
genesis.hash = GENESIS_HASH
genesis.nonce = GENESIS_NONCE
chain.append(genesis)

print("HELLCOIN NODE STARTED")
print("Genesis:", GENESIS_HASH)
print("Merkle:", MERKLE_ROOT)
print("Mining block 1...")
b1 = Block(1, chain[-1].hash, "Reward 50 HLC to miner H-address", int(time.time()))
chain.append(b1)
print("Block 1 mined!")
print("Hash:", b1.hash)
print("Nonce:", b1.nonce)
print("Balance: 50 HLC")
print("Chain length:", len(chain))
