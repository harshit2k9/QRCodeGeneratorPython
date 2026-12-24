# QR Code Generator (Python)

A command-line utility that generates QR codes in **SVG** and **PNG** formats from text or a URL.

## Requirements

- Python 3.9 or newer
- Dependencies listed in `requirements.txt`

## Setup

```bash
git clone https://github.com/harshit2k9/QRCodeGeneratorPython.git
cd QRCodeGeneratorPython

python -m venv .venv
```

Activate the virtual environment, then install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Generate a QR code using the default output filename:

```bash
python main.py "https://example.com"
```

Choose an output path and scale:

```bash
python main.py "Hello world" --output output/my-qr --scale 10
```

The command writes both `my-qr.svg` and `my-qr.png` under the `output/` directory.

## Command-line options

| Argument | Description | Default |
| --- | --- | --- |
| `content` | Text or URL to encode | Required |
| `--output` | Output filename without extension | `quickresponse` |
| `--scale` | Output scale; accepted range is 1–50 | `8` |

The program rejects blank content and scale values outside the supported range, and creates the output directory when needed.

## Project structure

- `main.py` — argument parsing, input validation and QR generation.
- `requirements.txt` — Python dependencies.

## Limitations

This is a local command-line utility. It does not provide a web interface, batch-processing workflow or automated test suite. Generated QR files are local output artifacts and should not be committed unless intentionally included as examples.

## License

No license is declared in this repository.