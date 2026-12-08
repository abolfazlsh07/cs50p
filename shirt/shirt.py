import sys

from PIL import Image, ImageOps


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python shirt.py input_image output_image")
    try:
        with Image.open(sys.argv[1]) as photo:
            shirt = Image.open("shirt.png")
            # Fit the input image to the overlay before applying the shirt.
            fitted = ImageOps.fit(photo, shirt.size)
            fitted.paste(shirt, (0, 0), shirt)
            fitted.save(sys.argv[2])
    except OSError as error:
        sys.exit(f"Image error: {error}")


if __name__ == "__main__":
    main()