# exad.py
import tiktoken
import yaml
from proof_of_savings import log_token_savings

# Optional: Verse personality toggle
VERSE_MODE = True

# Load ExAd configuration
def load_config():
    with open("config.yaml", "r") as f:
        return yaml.safe_load(f)

# Count tokens using tiktoken (GPT-4o by default)
def count_tokens(text, model="gpt-4"):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

# Execute optimized response flow
def exad_execute(prompt, model="gpt-4"):
    config = load_config()
    condensed_prompt = apply_prompt_filters(prompt, config["filters"])

    original_tokens = count_tokens(prompt, model)
    optimized_tokens = count_tokens(condensed_prompt, model)

    log_token_savings(original_tokens, optimized_tokens)

    print("⚙️  [ExAd] Condensed Prompt:\n")
    print(condensed_prompt)
    print("\n📊 Original Tokens:", original_tokens)
    print("📉 Optimized Tokens:", optimized_tokens)
    print("💰 Tokens Saved:", original_tokens - optimized_tokens)

    if VERSE_MODE:
        print("\n🧠 [Verse] Beautiful response mode active — optimize without neutering the vibe.")

# Apply basic ExAd filters (defined in config.yaml)
def apply_prompt_filters(prompt, filters):
    for phrase in filters.get("filler_phrases", []):
        prompt = prompt.replace(phrase, "")
    return prompt.strip()

# Main loop
if __name__ == "__main__":
    print("Welcome to ExAd v1.0")
    user_input = input("✍️  Enter your prompt: ")
    exad_execute(user_input)
