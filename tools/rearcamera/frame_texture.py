"""Draw the rear view camera's frame (t87_rearcamera_frame_ca), a bezel round the camera picture.

Usage: python -I frame_texture.py <output.png>, then convert with ImageToPAA (the _ca suffix gives
DXT5 with alpha) into addons/type87/data/ui/.

The frame control in config.cpp (RscRearCamera) is FRAME_W x FRAME_H GUI units with the picture
BEZEL units inside each edge; the 512 x 512 image is stretched over it, so the bezel and corners
are drawn in those units and come out even on screen.
"""
import sys

from PIL import Image, ImageDraw

FRAME_W, FRAME_H = 17.2, 13.2   # GUI units (square on screen), must match config.cpp
BEZEL = 0.6
CORNER = 0.6
SIZE = 512
SS = 4                          # supersampling


def main():
    n = SIZE * SS
    sx, sy = n / FRAME_W, n / FRAME_H  # pixels per unit
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    def rect(inset, colour, radius):
        box = (inset * sx, inset * sy, n - 1 - inset * sx, n - 1 - inset * sy)
        # rounded rectangle with elliptical corners, since x and y scale differently
        rx, ry = radius * sx, radius * sy
        d.rectangle((box[0] + rx, box[1], box[2] - rx, box[3]), fill=colour)
        d.rectangle((box[0], box[1] + ry, box[2], box[3] - ry), fill=colour)
        for cx, cy in ((box[0], box[1]), (box[2] - 2 * rx, box[1]), (box[0], box[3] - 2 * ry), (box[2] - 2 * rx, box[3] - 2 * ry)):
            d.ellipse((cx, cy, cx + 2 * rx, cy + 2 * ry), fill=colour)

    rect(0.0, (70, 74, 70, 255), CORNER)            # outer edge highlight
    rect(0.06, (34, 36, 34, 245), CORNER - 0.06)    # bezel
    rect(BEZEL - 0.08, (12, 13, 12, 255), 0.12)     # dark inner lip
    rect(BEZEL, (0, 0, 0, 0), 0.0)                  # opening for the picture
    img.resize((SIZE, SIZE), Image.LANCZOS).save(sys.argv[1])


if __name__ == "__main__":
    main()
