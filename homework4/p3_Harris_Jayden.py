import argparse
from collections.abc import Iterator
from pathlib import Path

from matplotlib import animation
from matplotlib import pyplot as plt
from matplotlib.image import AxesImage
import numpy as np


def convert_bw(img: np.ndarray) -> np.ndarray:
    pixel_average = np.mean(img, axis=2, keepdims=True).astype(np.uint8)
    return np.broadcast_to(pixel_average, img.shape).copy()


def image_gen(filename: str | Path, steps: int = 30) -> Iterator[np.ndarray]:
    if steps < 2:
        raise ValueError("steps must be at least 2")

    color = plt.imread(filename)
    grayscale = convert_bw(color)
    fade = np.linspace(0.0, 1.0, steps)
    fractions = np.concatenate((fade, fade[-2:0:-1]))

    while True:
        for fraction in fractions:
            frame = color * (1.0 - fraction) + grayscale * fraction
            yield frame.astype(np.uint8)


def main() -> None:
    default_photo = Path(__file__).with_name("florida-keys-800-480.jpg") #Grand_Teton-800-480.jpg for other img
    if not default_photo.is_file():
        attached_photo = default_photo.with_suffix(".webp")
        if attached_photo.is_file():
            default_photo = attached_photo

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "filename",
        nargs="?",
        type=Path,
        default=default_photo,
        help="Path to the RGB image to animate",
    )
    args = parser.parse_args()

    frames = image_gen(args.filename, steps=30)
    fig, ax = plt.subplots()
    image = ax.imshow(next(frames), interpolation="none", animated=True)
    ax.set_axis_off()
    ax.set_title("Color to B/W & Back to Color")

    def update_frame(frame: np.ndarray) -> tuple[AxesImage]:
        image.set_data(frame)
        return (image,)

    ani = animation.FuncAnimation(
        fig,
        update_frame,
        frames=frames,
        interval=60,
        repeat=False,
        cache_frame_data=False,
    )
    plt.show()


if __name__ == "__main__":
    main()
