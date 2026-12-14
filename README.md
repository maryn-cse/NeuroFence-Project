# NeuroFence: LLM Weight Poisoning & Backdoor Scanner

An offline desktop tool that checks a language model for signs of
hidden backdoors before it is used.

## Project Type
Software project (AI security). No special hardware required.

## Problem
A downloaded model can behave normally until a secret trigger word
makes it act in a harmful way. Such backdoors are hard to notice.

## Planned Modules
- **Model Sandbox:** load safetensors model files safely
- **Fuzzer:** test the model with many different prompts
- **Activation Tracker:** record layer activity using PyTorch hooks
- **Desktop App:** show neuron activity as a heatmap (PyQt)
- **Report:** PDF with model hash, tested inputs and safety score

## Tools
Python, PyTorch, Hugging Face Transformers, PyQt5

## Plan
| Week | Work |
|------|------|
| 1 | Model loading, hooks, basic desktop UI |
| 2 | Fuzzer and heatmap |
| 3 | Test backdoor and detection logic |
| 4 | PDF report and final polish |

## Status
Week 1: started on 14 December 2026
