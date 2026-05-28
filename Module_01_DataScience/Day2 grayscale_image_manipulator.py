import os
import sys
from pathlib import Path


os.environ.setdefault("MPLCONFIGDIR", str(Path("matplotlib_config").resolve()))

import matplotlib.image as mpimg
import numpy as np


DEFAULT_IMAGE_PATH = Path("day2_sample_image.jpg")
OUTPUT_PATH = Path("day2_image_matrix_results.png")


def create_sample_image(path):
    height, width = 360, 540
    y = np.linspace(0, 1, height)[:, None]
    x = np.linspace(0, 1, width)[None, :]

    red = np.repeat(x, height, axis=0)
    green = np.repeat(y, width, axis=1)
    blue = 0.45 + 0.35 * np.sin(8 * np.pi * x) * np.cos(6 * np.pi * y)

    image = np.stack([red, green, blue], axis=2)

    circle = (x - 0.68) ** 2 + (y - 0.38) ** 2 < 0.09
    image[circle] = [1.0, 0.78, 0.18]

    rectangle = (x > 0.08) & (x < 0.38) & (y > 0.58) & (y < 0.82)
    image[rectangle] = [0.12, 0.36, 0.92]

    mpimg.imsave(path, np.clip(image, 0, 1))


def load_image(path):
    image = mpimg.imread(path)

    if image.dtype == np.uint8:
        image = image / 255.0

    if image.ndim == 2:
        image = np.stack([image, image, image], axis=2)

    return image[:, :, :3]


def blur_image(image):
    padded = np.pad(image, ((1, 1), (1, 1), (0, 0)), mode="edge")
    blurred = np.zeros_like(image)

    for row_shift in range(3):
        for col_shift in range(3):
            blurred += padded[
                row_shift : row_shift + image.shape[0],
                col_shift : col_shift + image.shape[1],
                :,
            ]

    return blurred / 9


def to_rgb(image):
    if image.ndim == 2:
        return np.stack([image, image, image], axis=2)

    return image[:, :, :3]


def fit_to_canvas(image, canvas_height, canvas_width):
    rgb = to_rgb(image)
    fitted = np.ones((canvas_height, canvas_width, 3))

    height = min(canvas_height, rgb.shape[0])
    width = min(canvas_width, rgb.shape[1])
    fitted[:height, :width] = rgb[:height, :width]

    return fitted


def make_side_by_side_grid(images, rows=2, cols=4):
    canvas_height = max(image.shape[0] for _, image in images)
    canvas_width = max(image.shape[1] for _, image in images)
    grid = np.ones((rows * canvas_height, cols * canvas_width, 3))

    for index, (_, image) in enumerate(images):
        row = index // cols
        col = index % cols
        top = row * canvas_height
        left = col * canvas_width
        grid[
            top : top + canvas_height,
            left : left + canvas_width,
        ] = fit_to_canvas(image, canvas_height, canvas_width)

    return grid


image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE_PATH

if not image_path.exists():
    print(f"Image not found. Creating sample image: {image_path}")
    create_sample_image(image_path)

rgb_image = load_image(image_path)


grayscale = np.dot(rgb_image[:, :, :3], np.array([1 / 3, 1 / 3, 1 / 3]))


brighter = np.clip(grayscale + 0.25, 0, 1)
darker = np.clip(grayscale - 0.25, 0, 1)


horizontal_flip = grayscale[:, ::-1]
vertical_flip = grayscale[::-1, :]


height, width = grayscale.shape
row_start, row_end = height // 4, (height * 3) // 4
col_start, col_end = width // 4, (width * 3) // 4
cropped = grayscale[row_start:row_end, col_start:col_end]


blurred = blur_image(grayscale[:, :, None])[:, :, 0]

versions = [
    ("Original", rgb_image),
    ("Grayscale", grayscale),
    ("Brighter", brighter),
    ("Darker", darker),
    ("Horizontal Flip", horizontal_flip),
    ("Vertical Flip", vertical_flip),
    ("Cropped", cropped),
    ("Blurred", blurred),
]

result_grid = make_side_by_side_grid(versions)
mpimg.imsave(OUTPUT_PATH, np.clip(result_grid, 0, 1))

print(f"Loaded image shape: {rgb_image.shape}")
print(f"Grayscale matrix shape: {grayscale.shape}")
print(f"Cropped matrix shape: {cropped.shape}")
print("Preview order:")
for number, (title, _) in enumerate(versions, start=1):
    print(f"{number}. {title}")
print(f"Saved output preview: {OUTPUT_PATH}")
