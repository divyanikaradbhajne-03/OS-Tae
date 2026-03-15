import hashlib
import time


def hash_text(text):
    """
    Creates a SHA-256 hash of the input text
    """
    # 1. Encode the text to bytes
    text_bytes = text.encode('utf-8')

    # 2. Create hash object
    hash_object = hashlib.sha256(text_bytes)

    # 3. Get the hex digest
    return hash_object.hexdigest()


def demo_avalanche_effect():
    print("\n❄️  Demonstrating the Avalanche Effect ❄️")
    print("---------------------------------------")

    input1 = "Hello Blockchain"
    hash1 = hash_text(input1)
    print(f"Input 1: '{input1}'")
    print(f"Hash 1:  {hash1}")

    print("\nChanging just ONE character ('.' at the end)...")

    input2 = "Hello Blockchain."
    hash2 = hash_text(input2)
    print(f"Input 2: '{input2}'")
    print(f"Hash 2:  {hash2}")

    # Compare
    print("\nAre they similar? NO.")


def demo_mining_simulation():
    print("\n⛏️  Mining Simulation (Proof of Work) ⛏️")
    print("---------------------------------------")

    target_difficulty = 4  # Number of leading zeros
    prefix = '0' * target_difficulty

    block_data = "Block #100: Alice pays Bob 50 BTC"
    print(f"Mining Block Data: '{block_data}'")
    print(f"Target: Hash must start with '{prefix}'")

    nonce = 0
    start_time = time.time()

    while True:
        # Combine data + nonce
        text = f"{block_data}{nonce}"
        current_hash = hash_text(text)

        if current_hash.startswith(prefix):
            end_time = time.time()
            print(f"\n🎉 Success! Block Mined!")
            print(f"Nonce Found: {nonce}")
            print(f"Hash: {current_hash}")
            print(f"Time Taken: {end_time - start_time:.4f} seconds")
            break

        nonce += 1
        if nonce % 100000 == 0:
            print(f"Trying nonce {nonce}...", end='\r')


if __name__ == "__main__":
    print("--- 🔐 SHA-256 Hash Demo ---")

    while True:
        print("\n1. Hash Custom Text")
        print("2. Avalanche Effect Demo")
        print("3. Mining Simulation (Proof of Work)")
        print("4. Exit")

        choice = input("\nSelect option (1-4): ")

        if choice == '1':
            text = input("Enter text to hash: ")
            print(f"Hash: {hash_text(text)}")
        elif choice == '2':
            demo_avalanche_effect()
        elif choice == '3':
            demo_mining_simulation()
        elif choice == '4':
            break
        else:
            print("Invalid option")