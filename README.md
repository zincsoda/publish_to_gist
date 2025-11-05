# Publish to Gist

Simple Python scripts to publish and read messages from a GitHub Gist.

## Setup

1. Copy `config.example.json` to `config.json`
2. Add your GitHub token and Gist ID to `config.json`

## Usage

**Publish a message:**
```bash
python publish.py "Your message here"
```

**Read a message:**
```bash
python read.py
```

## Requirements

- Python 3
- `requests` library (install via `pip install requests`)

