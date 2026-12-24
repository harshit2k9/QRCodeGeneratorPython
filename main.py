from pathlib import Path
import argparse

import pyqrcode


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate SVG and PNG QR codes.")
    parser.add_argument("content", help="Text or URL to encode")
    parser.add_argument("--output", default="quickresponse", help="Output filename without extension")
    parser.add_argument("--scale", type=int, default=8, help="SVG/PNG scale (positive integer)")
    args = parser.parse_args()

    content = args.content.strip()
    if not content:
        parser.error("content must not be empty")
    if args.scale < 1 or args.scale > 50:
        parser.error("--scale must be between 1 and 50")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    code = pyqrcode.create(content)
    code.svg(str(output.with_suffix(".svg")), scale=args.scale)
    code.png(str(output.with_suffix(".png")), scale=args.scale)
    print(f"Created {output.with_suffix('.svg')} and {output.with_suffix('.png')}")


if __name__ == "__main__":
    main()
