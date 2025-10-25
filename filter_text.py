import yaml
import re
from pathlib import Path

def load_yaml_filters(path="filler_phrases.yml"):
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["filters"]["filler_phrases"]

def remove_fillers(text, fillers):
    rx = re.compile(r"\b(" + "|".join(map(re.escape, fillers)) + r")\b", flags=re.IGNORECASE)
    return rx.sub("", text)

if __name__ == "__main__":
    phrases = load_yaml_filters()
    sample = "I mean, you know, I was like basically trying to say it works."
    cleaned = remove_fillers(sample, phrases)
    print(cleaned)
