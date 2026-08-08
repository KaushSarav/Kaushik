"""A basic command-line image filtering program using OpenCV."""

import argparse
from pathlib import Path

import cv2


def apply_filter(image, filter_name):
    """Apply the selected filter and return the processed image."""
    if filter_name == "grayscale":
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    if filter_name == "blur":
        return cv2.GaussianBlur(image, (15, 15), 0)
    if filter_name == "edges":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return cv2.Canny(gray, 100, 200)
    if filter_name == "sharpen":
        blurred = cv2.GaussianBlur(image, (0, 0), 3)
        return cv2.addWeighted(image, 1.5, blurred, -0.5, 0)

    raise ValueError(f"Unknown filter: {filter_name}")


def main():
    parser = argparse.ArgumentParser(description="Apply a filter to an image.")
    parser.add_argument("input", type=Path, help="Path to the input image")
    parser.add_argument(
        "--filter",
        choices=("grayscale", "blur", "edges", "sharpen"),
        default="grayscale",
        help="Filter to apply (default: grayscale)",
    )
    args = parser.parse_args()

    image = cv2.imread(str(args.input))
    if image is None:
        parser.error(f"Could not read input image: {args.input}")

    result = apply_filter(image, args.filter)
    output_dir = args.input.parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Example: photo.webp becomes photo_blur.webp.
    output_path = output_dir / f"{args.input.stem}_{args.filter}{args.input.suffix}"

    if not cv2.imwrite(str(output_path), result):
        parser.error(f"Could not save output image: {output_path}")

    print(f"Applied '{args.filter}' filter and saved: {output_path}")


if __name__ == "__main__":
    main()
