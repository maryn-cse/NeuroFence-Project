# NeuroFence: LLM Weight Poisoning & Backdoor Scanner

NeuroFence is an offline AI security tool designed to scan language models for unusual activation patterns that may indicate hidden backdoors or weight poisoning.

It uses Python and PyTorch to monitor model layer activations, compare them with baseline values, and display scan results through a web dashboard.

## Project Type

Software Project – Artificial Intelligence and Cybersecurity.

No special hardware is required.

## Problem Statement

A downloaded language model may behave normally for regular prompts but produce unexpected behaviour when it receives a specific trigger input.

These hidden backdoors can be difficult to identify through normal testing.

NeuroFence aims to help identify unusual model activation patterns through prompt scanning and baseline comparison.

## Objectives

- Load language models safely in an offline environment.
- Scan model responses using different prompts.
- Monitor internal layer activation values.
- Compare activation values with a normal baseline.
- Identify unusual activation deviations.
- Display scan results through a dashboard.
- Maintain scan history and generate security reports.

## Key Features

### 1. Model Sandbox
- Loads the DistilGPT-2 model.
- Uses local model files in Safetensors format.
- Calculates the model's SHA-256 hash.

### 2. Prompt Scanner
- Accepts user prompts for scanning.
- Processes prompts through the language model.
- Collects layer activation information.

### 3. Activation Tracker
- Uses PyTorch hooks to monitor layer activity.
- Records activation values from model layers.
- Helps identify unusual activation patterns.

### 4. Baseline Comparison
- Compares current activation values with baseline values.
- Calculates activation deviation ratios.
- Highlights unusual changes for further investigation.

### 5. Security Dashboard
- Displays model loading status.
- Shows model hash information.
- Provides a prompt scanning interface.
- Displays scan results and activation heatmaps.

### 6. Scan History
- Stores previous scan records.
- Displays scan results in a history table.
- Provides a Refresh History option.
- Includes a Clear History option with confirmation.
- Automatically refreshes statistics after clearing history.

### 7. Scan Statistics
- Displays the total number of scans.
- Shows counts of different scan result categories.

### 8. Security Report
- Generates a downloadable JSON security report.
- Includes scan information and model details.

## Scan Result Classification

| Result | Activation Ratio |
|---|---|
| Looks Normal | Below 1.5x |
| Needs Review | 1.5x to below 2.0x |
| High Deviation | 2.0x or above |

**Note:** Activation deviation is an indicator for further investigation. It does not independently prove that a model contains a backdoor.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Safetensors
- Flask
- HTML
- CSS
- JavaScript
- JSON
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
NeuroFence-Project/
│
├── app.py
├── baseline.json
├── scan_history.json
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── data/
│   └── ml/
│       └── autoencoder.pt
│
└── README.md
```

*Note: The project structure may change as development continues.*

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/maryn-cse/NeuroFence-Project.git
```

### 2. Open the Project Folder

```bash
cd NeuroFence-Project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Development Plan

| Week | Planned Work |
|---|---|
| Week 1 | Model loading, PyTorch hooks and basic dashboard |
| Week 2 | Prompt fuzzer and activation heatmap |
| Week 3 | Backdoor testing and detection logic |
| Week 4 | PDF report generation and final improvements |

## Current Project Status

**Project Started:** 14 December 2026

**Latest Update:** 26 December 2026

Completed features:
- Offline model loading.
- Model SHA-256 hash calculation.
- Prompt scanning.
- Layer activation monitoring.
- Baseline comparison.
- Activation deviation classification.
- Security dashboard.
- Activation heatmap.
- Scan history management.
- Scan statistics.
- Clear scan history with confirmation.
- JSON security report generation.

**Status:** Ongoing Development

## Future Improvements

- Improve prompt fuzzing with more test cases.
- Perform controlled backdoor testing.
- Improve activation visualization.
- Add PDF security report generation.
- Improve detection accuracy and validation.

## Disclaimer

NeuroFence is a research and educational AI security project. Activation deviations alone cannot confirm model backdoors. Further behavioural testing and validation are required.



