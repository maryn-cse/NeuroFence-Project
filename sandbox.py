import hashlib
from pathlib import Path

import torch
from huggingface_hub import snapshot_download
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "distilbert/distilgpt2"


def download_model(model_name=MODEL_NAME):
    """Download only data files (no executable code) and return the folder."""
    return Path(snapshot_download(
        model_name,
        allow_patterns=["*.json", "*.txt", "*.safetensors"],
    ))


def get_hash(folder):
    """SHA-256 fingerprint of the weights file."""
    sha = hashlib.sha256()
    with open(Path(folder) / "model.safetensors", "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def load_model(folder):
    """Load tokenizer and model from safetensors files only."""
    tokenizer = AutoTokenizer.from_pretrained(folder)
    model = AutoModelForCausalLM.from_pretrained(folder, use_safetensors=True)
    model.eval()
    return tokenizer, model


def get_layer_activity(tokenizer, model, text):
    """Return the average activity of every layer for one input text."""
    activations = {}
    handles = []

    def make_hook(name):
        def hook(module, inputs, output):
            activations[name] = output.detach().abs().mean().item()
        return hook

    for i, block in enumerate(model.transformer.h):
        handles.append(block.mlp.register_forward_hook(make_hook(f"layer_{i}")))

    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        model(**inputs)

    for h in handles:
        h.remove()
    return activations


if __name__ == "__main__":
    folder = download_model()
    print("SHA-256:", get_hash(folder))

    tokenizer, model = load_model(folder)
    print("Parameters:", sum(p.numel() for p in model.parameters()))

    result = get_layer_activity(tokenizer, model, "Hello, how are you?")
    for name, value in result.items():
        print(name, round(value, 4))