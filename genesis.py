import hashlib
import struct
import time

# HELLCOIN параметри
MESSAGE = "HELLCOIN 12 Dec 2026 - Born in Bulgaria"
GENESIS_TIME = 1797072000  # 12 Dec 2026
BITS = 0x1d00ffff

def double_sha256(x):
    return hashlib.sha256(hashlib.sha256(x).digest()).digest()

def create_coinbase_tx(msg):
    # опростена 【entity-coinbase¦canonical_name=coinbase】 транзакция с Genesis съобщението
    tx = b"\x01\x00\x00\x00"  # version
    tx += b"\x01"  # 1 input
    tx += b"\x00" * 32  # prev tx = 0
    tx += b"\xff\xff\xff\xff"  # prev index
    script = b"\x04\xff\xff\x00\x1d\x01\x04" + bytes([len(msg)]) + msg.encode()
    tx += bytes([len(script)]) + script
    tx += b"\xff\xff\xff\xff"  # sequence
    tx += b"\x01"  # 1 output
    tx += struct.pack("<Q", 50 * 100000000)  # 50 HLC
    pk_script = b"\x41\x04" + b"\x00" * 65 + b"\xac"
    tx += bytes([len(pk_script)]) + pk_script
    tx += b"\x00\x00\x00\x00"  # locktime
    return tx

【entity-coinbase¦canonical_name=coinbase】 = create_coinbase_tx(MESSAGE)
merkle_root = double_sha256(【entity-coinbase¦canonical_name=coinbase】)

print("HELLCOIN Genesis търсене...")
print("Съобщение:", MESSAGE)
print("Merkle Root:", merkle_root[::-1].hex())
print("Търся nonce... изчакай")

nonce = 0
while True:
    header = struct.pack("<I", 1)  # version
    header += b"\x00" * 32  # prev block
    header += merkle_root
    header += struct.pack("<I", GENESIS_TIME)
    header += struct.pack("<I", BITS)
    header += struct.pack("<I", nonce)
    h = double_sha256(header)
    # проверка: hash трябва да започва с 0000 (за тест)
    if h[::-1].hex().startswith("0000"):
        print("")
        print("НАМЕРЕНО!")
        print("Genesis Hash:", h[::-1].hex())
        print("Merkle Root:", merkle_root[::-1].hex())
        print("Time:", GENESIS_TIME)
        print("Nonce:", nonce)
        print("Bits:", hex(BITS))
        break
    nonce += 1
    if nonce % 50000 == 0:
        print("Пробвани:", nonce)
