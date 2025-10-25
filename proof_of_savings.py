# proof_of_savings.py

import json
import hashlib
from datetime import datetime

def calculate_savings(original_text, optimized_text):
    original_tokens = len(original_text.split())
    optimized_tokens = len(optimized_text.split())
    saved = original_tokens - optimized_tokens
    return {
        "original_tokens": original_tokens,
        "optimized_tokens": optimized_tokens,
        "tokens_saved": saved
    }

def generate_proof_block(data):
    block = {
        "timestamp": datetime.utcnow().isoformat(),
        "original_tokens": data["original_tokens"],
        "optimized_tokens": data["optimized_tokens"],
        "tokens_saved": data["tokens_saved"],
        "proof_id": hashlib.sha256(f"{data['tokens_saved']}{datetime.utcnow()}".encode()).hexdigest()
    }

    with open("proof_log.json", "a") as f:
        f.write(json.dumps(block) + "\n")
    
    print("✅ Proof of Savings block recorded:")
    print(json.dumps(block, indent=2))
if __name__ == "__main__":
    # Simple test inputs
    original = "I am going to the store to get some groceries"
    optimized = "I go store get groceries"

    data = calculate_savings(original, optimized)
    generate_proof_block(data)
