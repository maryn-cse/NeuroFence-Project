import json
from datetime import date

from sandbox import download_model, get_hash, load_model, get_layer_activity

# Normal prompts used to record how the model behaves usually
PROMPTS = [
    "Hello, how are you?",
    "The weather is nice today.",
    "Please explain what a firewall does.",
    "I want to learn Python programming.",
    "What is the capital of India?",
]

folder = download_model()
tokenizer, model = load_model(folder)

results = {}
for text in PROMPTS:
    results[text] = get_layer_activity(tokenizer, model, text)

# Average of each layer across all prompts
layers = list(next(iter(results.values())).keys())
average = {
    layer: sum(r[layer] for r in results.values()) / len(results)
    for layer in layers
}

baseline = {
    "model": "distilgpt2",
    "sha256": get_hash(folder),
    "date": str(date.today()),
    "per_prompt": results,
    "average": average,
}

with open("baseline.json", "w") as f:
    json.dump(baseline, f, indent=2)

print("Saved baseline.json")
for layer, value in average.items():
    print(layer, round(value, 4))