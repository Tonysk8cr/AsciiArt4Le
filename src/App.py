#Developed by Anthony Villalobos on 12/23/2026  
#Hello there :) 
import argparse
from pathlib import Path

from PIL import Image, ImageOps

# Darkest to lightest
density = 'Ñ@#W$9876543210?!abc;:+=-,._ '
mainPath = Path(__file__)


def imagePath(path):
    # Get the project directory (parent of the src directory)
    parent_directory = path.resolve().parent.parent

    # Construct the path to the 'Images' folder
    images_folder_path = parent_directory / 'Images'

    return images_folder_path / 'Hola.png'


def preload(path, invert=False):
    with Image.open(path) as source:
        # Phone photos store their rotation separately from the pixels
        image = ImageOps.exif_transpose(source)

    if image.has_transparency_data:
        # Pick the background that ends up as blank space
        background = Image.new("RGBA", image.size, "black" if invert else "white")
        image = Image.alpha_composite(background, image.convert("RGBA"))

    # "L" = grayscale, one brightness value (0-255) per pixel
    image = image.convert("L")
    return ImageOps.invert(image) if invert else image


def draw(image, width=100):
    # Terminal characters are about twice as tall as they are wide
    height = max(1, round(width * image.height / image.width / 2))
    image = image.resize((width, height))

    rows = []
    for j in range(height):
        row = ''
        for i in range(width):
            brightness = image.getpixel((i, j))
            row += density[brightness * len(density) // 256]
        rows.append(row)
    return '\n'.join(rows)


def positiveInt(text):
    number = int(text)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def main(args=None):
    parser = argparse.ArgumentParser(description="Turn an image into ASCII art.")
    parser.add_argument("image", nargs="?", type=Path, default=imagePath(mainPath),
                        help="image to convert (default: Images/Hola.png)")
    parser.add_argument("-w", "--width", type=positiveInt, default=100,
                        help="characters per line (default: 100)")
    parser.add_argument("-i", "--invert", action="store_true",
                        help="use dense characters for bright areas (for photos on a dark terminal)")
    parser.add_argument("-o", "--output", type=Path,
                        help="save to this text file instead of printing")
    options = parser.parse_args(args)

    try:
        image = preload(options.image, options.invert)
    except (OSError, Image.DecompressionBombError) as error:
        parser.error(f"can't open image: {error}")

    art = draw(image, options.width)

    if options.output is None:
        print(art)
        return

    if options.output.exists() and options.output.samefile(options.image):
        parser.error("--output would overwrite the image")
    try:
        options.output.write_text(art + '\n', encoding="utf-8")
    except OSError as error:
        parser.error(f"can't save: {error}")
    print(f"Saved to {options.output}")


if __name__ == "__main__":
    main()
