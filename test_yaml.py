import yaml

yaml_text = """
filters:
  filler_phrases:
    - "just wanted to"
    - "kind of"
    - "basically"
    - "actually"
    - "I mean"
    - "you know"
    - "sort of"
    - "like"
    - "Uh"
"""

data = yaml.safe_load(yaml_text)
print(data["filters"]["filler_phrases"])
