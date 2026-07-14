#!/usr/bin/env python3
"""
ASCII Art Photo Converter
Converts any image into ASCII art — in color or grayscale — right in your terminal.
"""

import argparse
import shutil
import sys
from PIL import Image

# Characters ordered from darkest (dense) to lightest (sparse)
ASCII_CHARS = "@%#*+=-:. "


def get_terminal_width():
    """Get current terminal width, fallback to 80."""
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return 80


def resize_image(image, new_width):
    width, height = image.size
    # Terminal characters are taller than wide, so we compress height a bit
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.55)
    return image.resize((new_width, max(new_height, 1)))


def pixel_to_char(pixel_value):
    """Map a grayscale pixel value (0-255) to an ASCII character."""
    index = int(pixel_value / 255 * (len(ASCII_CHARS) - 1))
    return ASCII_CHARS[index]


def image_to_ascii_grayscale(image, width):
    image = resize_image(image, width)
    grayscale_image = image.convert("L")

    ascii_str = ""
    for pixel_value in grayscale_image.getdata():
        ascii_str += pixel_to_char(pixel_value)

    # Break the long string into lines matching the image width
    pixel_count = len(ascii_str)
    ascii_lines = [
        ascii_str[i:i + width] for i in range(0, pixel_count, width)
    ]
    return "\n".join(ascii_lines)


def image_to_ascii_color(image, width):
    image = resize_image(image, width).convert("RGB")
    grayscale_image = image.convert("L")

    pixels = list(image.getdata())
    gray_pixels = list(grayscale_image.getdata())

    lines = []
    row = []
    for i, (r, g, b) in enumerate(pixels):
        char = pixel_to_char(gray_pixels[i])
        # ANSI 24-bit color escape code
        colored_char = f"\x1b[38;2;{r};{g};{b}m{char}\x1b[0m"
        row.append(colored_char)

        if (i + 1) % width == 0:
            lines.append("".join(row))
            row = []

    if row:
        lines.append("".join(row))

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Convert an image into ASCII art in your terminal."
    )
    parser.add_argument("image_path", help="Path to the image file")
    parser.add_argument(
        "-w", "--width", type=int, default=None,
        help="Output width in characters (default: auto-fit terminal)"
    )
    parser.add_argument(
        "--color", action="store_true",
        help="Render in color (uses original image colors)"
    )
    parser.add_argument(
        "-o", "--output", type=str, default=None,
        help="Save output to a text file instead of only printing"
    )

    args = parser.parse_args()

    try:
        image = Image.open(args.image_path)
    except FileNotFoundError:
        print(f"Error: File not found: {args.image_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: Could not open image. {e}")
        sys.exit(1)

    width = args.width if args.width else min(get_terminal_width(), 120)

    if args.color:
        ascii_art = image_to_ascii_color(image, width)
    else:
        ascii_art = image_to_ascii_grayscale(image, width)

    print(ascii_art)

    if args.output:
        # Strip ANSI codes before saving to a plain text file
        import re
        plain_art = re.sub(r"\x1b\[[0-9;]*m", "", ascii_art)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(plain_art)
        print(f"\nSaved ASCII art to: {args.output}")


if __name__ == "__main__":
    main()
