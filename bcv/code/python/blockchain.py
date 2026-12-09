"""TechVibe24 - Build a blockchain in Python (no extra libraries needed)."""
import hashlib, json, time


def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


def merkle_root(txs):
    level = [sha256(t) for t in txs] or [sha256("")]
    while len(level) > 1:
        if len(level) % 2:                      # odd count: copy the last hash
            level.append(level[-1])
        level = [sha256(level[i] + level[i + 1]) for i in range(0, len(level), 2)]
    return level[0]


class Block:
    def __init__(self, index, txs, prev_hash, difficulty):
        self.index = index
        self.timestamp = time.time()
        self.txs = txs
        self.merkle = merkle_root(txs)
        self.prev_hash = prev_hash
        self.difficulty = difficulty
        self.nonce = 0
        self.hash = self.compute_hash()

    def header(self):
        return json.dumps([self.index, self.timestamp, self.merkle,
                           self.prev_hash, self.difficulty, self.nonce])

    def compute_hash(self):
        return sha256(self.header())

    def mine(self):                             # proof of work
        target = "0" * self.difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.compute_hash()


class Blockchain:
    def __init__(self, difficulty=4):
        self.difficulty = difficulty
        self.pending = []
        genesis = Block(0, ["genesis"], "0" * 64, difficulty)
        genesis.mine()
        self.chain = [genesis]

    def add_tx(self, sender, receiver, amount):
        self.pending.append(f"{sender}->{receiver}:{amount}")

    def mine_block(self):
        block = Block(len(self.chain), self.pending, self.chain[-1].hash, self.difficulty)
        block.mine()
        self.chain.append(block)
        self.pending = []
        return block

    def is_valid(self):
        for prev, cur in zip(self.chain, self.chain[1:]):
            if cur.merkle != merkle_root(cur.txs):
                return False                    # a transaction was changed
            if cur.hash != cur.compute_hash():
                return False                    # the header was changed
            if not cur.hash.startswith("0" * cur.difficulty):
                return False                    # no proof of work
            if cur.prev_hash != prev.hash:
                return False                    # the chain link is broken
        return True


if __name__ == "__main__":
    bc = Blockchain(difficulty=4)
    bc.add_tx("Alice", "Bob", 5)
    bc.add_tx("Bob", "Carol", 2)
    bc.mine_block()
    bc.add_tx("Carol", "Dan", 1)
    bc.mine_block()
    for b in bc.chain:
        print(b.index, b.nonce, b.hash[:16], b.prev_hash[:16], b.txs)
    print("valid:", bc.is_valid())
    bc.chain[1].txs[0] = "Alice->Bob:500"       # try to cheat!
    print("after tampering, valid:", bc.is_valid())
