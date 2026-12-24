# QR Code Generator (Python)

A command-line utility that creates SVG and PNG QR codes from text or a URL.

## Setup

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py "https://example.com"
python main.py "Hello world" --output output/my-qr --scale 10
```

The script creates both `.svg` and `.png` files. It validates empty input and scale values and creates the output directory when needed.
