import hashlib
import time
from typing import List, Optional


class Block:
    def __init__(self, index: int, previous_hash: str, data: str, timestamp: Optional[float] = None):
        self.index = index
        self.previous_hash = previous_hash
        self.data = data
        self.timestamp = timestamp or time.time()
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        raw = f"{self.index}{self.previous_hash}{self.data}{self.timestamp}{self.nonce}"
        return hashlib.sha256(raw.encode()).hexdigest()

    def mine_block(self, difficulty: int):
        """简单的工作量证明：哈希前缀必须是指定数量的0"""
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"Block mined: {self.hash}")


class Blockchain:
    def __init__(self, difficulty: int = 2):
        self.chain: List[Block] = [self.create_genesis_block()]
        self.difficulty = difficulty

    def create_genesis_block(self) -> Block:
        return Block(0, "0", "Genesis Block")

    def get_latest_block(self) -> Block:
        return self.chain[-1]

    def add_block(self, data: str):
        previous_block = self.get_latest_block()
        new_block = Block(
            index=previous_block.index + 1,
            previous_hash=previous_block.hash,
            data=data
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # 检查当前区块哈希是否正确
            if current.hash != current.calculate_hash():
                return False

            # 检查是否正确链接前一个区块
            if current.previous_hash != previous.hash:
                return False

        return True


if __name__ == "__main__":
    # 创建区块链，难度设为2（可以改成3或4体验更慢的挖矿）
    my_blockchain = Blockchain(difficulty=2)

    print("Mining block 1...")
    my_blockchain.add_block("First transaction: Alice sends 10 coins to Bob")

    print("Mining block 2...")
    my_blockchain.add_block("Second transaction: Bob sends 5 coins to Charlie")

    print("Mining block 3...")
    my_blockchain.add_block("Third transaction: Charlie sends 2 coins to Alice")

    print("\nBlockchain valid?", my_blockchain.is_chain_valid())

    print("\n--- Full Chain ---")
    for block in my_blockchain.chain:
        print(f"Index: {block.index}")
        print(f"Hash: {block.hash}")
        print(f"Previous Hash: {block.previous_hash}")
        print(f"Data: {block.data}")
        print(f"Nonce: {block.nonce}")
        print("-" * 50)
