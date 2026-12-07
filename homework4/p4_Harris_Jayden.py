import argparse
from collections.abc import Sequence
from pathlib import Path

import numpy as np

import image_blur

_DEFAULT_BLUR_SIZES = (25, 17, 7, 1, 5, 11, 19)


def img_miniature(
    img: np.ndarray, blur_sizes: Sequence[int] = _DEFAULT_BLUR_SIZES
) -> np.ndarray:
    
    if len(set(blur_sizes)) < 3 or any(
        size < 1 or size % 2 == 0 for size in blur_sizes
    ):
        raise ValueError("Use at least three distinct positive odd blur sizes.")

    height = img.shape[0]
    if height < len(blur_sizes):
        raise ValueError("The image needs at least one row per band.")

    is_float = np.issubdtype(img.dtype, np.floating)
    pixels = np.rint(img * 255).astype(np.uint8) if is_float else img
    result = img.copy()
    padding = max(blur_sizes) // 2
    padded = np.pad(
        pixels, ((padding, padding), (padding, padding), (0, 0)), mode="edge"
    )
    band_edges = np.linspace(0, height, len(blur_sizes) + 1, dtype=int)

    for top, bottom, size in zip(band_edges, band_edges[1:], blur_sizes):
        if size == 1:
            continue
        radius = size // 2

        rows = padded[padding + top - radius:padding + bottom + radius]
        weights = np.ones((size, size))
        blurred = image_blur.img_blur(rows, weights)
        band = blurred[radius:radius + bottom - top, padding:-padding]
        result[top:bottom] = band / 255.0 if is_float else band

    return result


def main() -> None:
    folder = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "original", nargs="?", type=Path, default=folder / "sunset.jpg"
    )
    parser.add_argument(
        "output", nargs="?", type=Path, default=folder / "sunset_miniature.png"
    )
    args = parser.parse_args()
    if args.original.resolve() == args.output.resolve():
        parser.error("Choose a different file for the output.")

    original = image_blur.image_load(args.original)
    miniature = img_miniature(original)
    image_blur.image_save(args.output, miniature)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
