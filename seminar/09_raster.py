"""
Exercise: Rasterization - how vector shapes become pixels
=========================================================
Computer graphics - IT seminar

Goal: a vector image is just a description ("a line from A to B",
"a circle with centre C and radius r"). A screen can only light up pixels.
Rasterization is the step in between: deciding WHICH pixels to colour.
You will write it yourself - a line, a filled circle and then a whole
small scene, like a browser drawing an SVG file.

Your work: draw_line_basic, draw_line_dda, fill_circle, render_scene.
Already done, for those interested: draw_line_bresenham (a faster line
using whole numbers only) and fill_circle_aa (circle with a smooth edge).

Usage:
    python raster.py

No photo is needed. The program opens a window with a tiny canvas
(48 x 32 pixels) shown magnified, so that every pixel is a visible square.
Buttons at the top draw test patterns with your functions:

    Basic / DDA / Bresenham   a "fan" of 16 lines in all directions
    Scene                     a small picture described like an SVG file
    Circles / AA circles      filled circles, without / with smoothing

    Resolution - / +          the same drawing on a canvas 1x to 4x larger
    Grid                      show / hide the pixel grid
    Ideal                     show / hide the exact vector shape (thin
                              pink line) on top of your pixels
                              (grid and overlay are hidden at 4x, where
                              the pixels are too small for them)
    Save                      store the current view to the "output/" folder

Rules: you may only change pixels with put_pixel(). Do not use
ImageDraw or any other ready-made drawing functions - the program itself
uses ImageDraw only to draw the grid and the pink "ideal" shapes.

Setup (one time):
    pip install pillow
    # or, if pip is not found / belongs to another Python:
    python -m pip install pillow

Coordinates: x grows to the right, y grows DOWN (like in SVG and on every
screen). Pixel (0, 0) is the top-left corner. The centre of pixel (x, y)
lies exactly at the point (x, y).
"""

import math
import os
import sys

try:
    from PIL import Image, ImageDraw
except ModuleNotFoundError:
    # Friendly message instead of a raw traceback.
    print("Error: the Pillow library is not installed (No module named 'PIL').")
    print()
    print("Install it with one of these commands:")
    print("    pip install pillow")
    print("    python -m pip install pillow")
    print()
    print("Tip: 'python -m pip' installs into the same Python that runs this")
    print("script, which avoids most problems with multiple Python versions.")
    sys.exit(1)


VIEWBOX_WIDTH = 48      # size of the "drawing paper" in scene units,
VIEWBOX_HEIGHT = 32     # like viewBox="0 0 48 32" in an SVG file

MAX_VIEW_WIDTH = 960    # the magnified canvas must fit into this area
MAX_VIEW_HEIGHT = 600

BACKGROUND = (255, 255, 255)
INK = (32, 44, 96)            # default drawing colour
IDEAL_COLOR = (235, 0, 140)   # colour of the exact vector shape overlay
GRID_COLOR = (215, 215, 215)


# ---------------------------------------------------------------------------
# Helper functions (already done - you do not need to change them)
# ---------------------------------------------------------------------------

pixel_count = 0   # how many times put_pixel() was called (shown in status)


def create_canvas(width, height):
    """Create a new white canvas of the given size in pixels."""
    return Image.new("RGB", (width, height), BACKGROUND)


def put_pixel(img, x, y, color=INK):
    """Colour the pixel (x, y). Pixels outside the canvas are ignored.

    x and y must be whole numbers - a pixel either exists or it does not.
    """
    global pixel_count
    if not isinstance(x, int) or not isinstance(y, int):
        raise TypeError(f"pixel coordinates must be int, got ({x!r}, {y!r})"
                        " - round them with to_pixel()")
    pixel_count += 1
    width, height = img.size
    if 0 <= x < width and 0 <= y < height:
        img.putpixel((x, y), color)


def get_pixel(img, x, y):
    """Return the colour (R, G, B) of pixel (x, y)."""
    return img.getpixel((x, y))


def to_pixel(value):
    """Round a coordinate to the nearest whole pixel (2.5 -> 3).

    Python's own round() rounds 2.5 to 2 ("banker's rounding"),
    which would make lines slightly asymmetric - use this instead.
    """
    return math.floor(value + 0.5)


def clamp(value):
    """Round a value and limit it to the range 0-255."""
    return max(0, min(255, int(round(value))))


# ---------------------------------------------------------------------------
# Your work starts here
# ---------------------------------------------------------------------------

def draw_line_basic(img, x0, y0, x1, y1, color=INK):
    """1) Basic line using the equation y = k*x + q.

    k = (y1 - y0) / (x1 - x0)     slope
    q = y0 - k * x0               where the line crosses x = 0
    For every x from x0 to x1 compute y and colour (x, to_pixel(y)).
    Then look closely at the result - it is NOT correct for every line.
    """
    # TODO
    raise NotImplementedError("Implement draw_line_basic()")


def draw_line_dda(img, x0, y0, x1, y1, color=INK):
    """2) Line that works in every direction (DDA algorithm).

    Make as many steps as the LONGER of the two distances |dx| and |dy|.
    In every step move a constant amount in x and in y and round both.
    """
    # TODO
    raise NotImplementedError("Implement draw_line_dda()")


def fill_circle(img, cx, cy, r, color=INK):
    """3) Filled circle.

    A pixel belongs to the circle when its centre is inside:
        (x - cx)**2 + (y - cy)**2 <= r**2
    Only test pixels inside the square around the circle.
    """
    # TODO
    raise NotImplementedError("Implement fill_circle()")


def render_scene(img, scene, scale):
    """4) Draw a whole scene - a tiny "SVG renderer".

    'scene' is a list of shapes in scene units (viewBox 48 x 32):
        ("line", x0, y0, x1, y1, color)
        ("polygon", [(x, y), (x, y), ...], color)    closed outline
        ("circle", cx, cy, r, color)                 filled
    Multiply every coordinate by 'scale'. Lines and polygons: round the
    coordinates with to_pixel() and draw with draw_line_dda().
    Circles: call fill_circle().
    """
    # TODO
    raise NotImplementedError("Implement render_scene()")


# ---------------------------------------------------------------------------
# For those interested (already done - read it, you do not have to change it)
# ---------------------------------------------------------------------------

def draw_line_bresenham(img, x0, y0, x1, y1, color=INK):
    """Bresenham's line algorithm (1962) - whole numbers only, no division.

    Same result as DDA, but it never needs decimal numbers.
    The idea for a flat line going right (0 <= dy <= dx): step one pixel
    to the right every time and only decide whether y stays or moves by 1.
    'error' remembers how far the exact line is from the drawn pixel.
    Everything is multiplied by 2*dx so that it stays a whole number:
    "the line moved by dy/dx" becomes "error += 2*dy" and
    "half a pixel" becomes "dx".
    """
    steep = abs(y1 - y0) > abs(x1 - x0)
    if steep:                    # steep line: swap the roles of x and y
        x0, y0 = y0, x0
        x1, y1 = y1, x1
    if x0 > x1:                  # always draw from left to right
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    dx = x1 - x0
    dy = abs(y1 - y0)
    step_y = 1 if y1 > y0 else -1
    error = 0
    y = y0
    for x in range(x0, x1 + 1):
        if steep:
            put_pixel(img, y, x, color)   # swap back when drawing
        else:
            put_pixel(img, x, y, color)
        error += 2 * dy
        if error >= dx:          # the exact line is half a pixel away
            y += step_y
            error -= 2 * dx


def fill_circle_aa(img, cx, cy, r, color=INK, samples=4):
    """Filled circle with antialiasing (smooth edge) - supersampling.

    Every pixel is split into samples x samples small points. The share
    of points inside the circle ('coverage', 0 to 1) decides how much of
    the circle colour is mixed into the pixel: half covered = half-way
    between the old colour and the circle colour.
    """
    width, height = img.size
    for y in range(math.floor(cy - r), math.ceil(cy + r) + 1):
        for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
            if not (0 <= x < width and 0 <= y < height):
                continue
            inside = 0
            for j in range(samples):
                for i in range(samples):
                    sx = x - 0.5 + (i + 0.5) / samples
                    sy = y - 0.5 + (j + 0.5) / samples
                    if (sx - cx) ** 2 + (sy - cy) ** 2 <= r ** 2:
                        inside += 1
            if inside == 0:
                continue
            coverage = inside / (samples * samples)
            old = get_pixel(img, x, y)
            new = tuple(clamp(o + (c - o) * coverage)
                        for o, c in zip(old, color))
            put_pixel(img, x, y, new)


# ---------------------------------------------------------------------------
# Test patterns (already done)
# Each pattern draws on the canvas and returns the list of exact shapes
# in pixel coordinates, which the window draws as the pink "ideal" overlay.
# ---------------------------------------------------------------------------

# The same picture as this SVG file (scene units, y grows down):
#
# <svg viewBox="0 0 48 32" xmlns="http://www.w3.org/2000/svg">
#   <line x1="1" y1="27" x2="46" y2="27" stroke="green"/>
#   <polygon points="8,27 8,15 24,15 24,27" fill="none" stroke="brown"/>
#   <polygon points="6,15 16,5 26,15" fill="none" stroke="red"/>
#   <polygon points="13,27 13,20 18,20 18,27" fill="none" stroke="brown"/>
#   <line x1="37" y1="27" x2="37" y2="21" stroke="brown"/>
#   <circle cx="37" cy="18" r="3.5" fill="green"/>
#   <circle cx="40" cy="7" r="4" fill="orange"/>
# </svg>
SCENE = [
    ("line", 1, 27, 46, 27, (40, 140, 60)),
    ("polygon", [(8, 27), (8, 15), (24, 15), (24, 27)], (120, 70, 30)),
    ("polygon", [(6, 15), (16, 5), (26, 15)], (200, 40, 40)),
    ("polygon", [(13, 27), (13, 20), (18, 20), (18, 27)], (120, 70, 30)),
    ("line", 37, 27, 37, 21, (120, 70, 30)),
    ("circle", 37, 18, 3.5, (40, 140, 60)),
    ("circle", 40, 7, 4, (235, 150, 20)),
]

CIRCLES = [(8, 16, 2.5), (21, 16, 5.2), (37, 16, 9.5)]   # scene units


def fan_lines(width, height):
    """16 lines from the centre of the canvas to all directions."""
    cx, cy = width // 2, height // 2
    radius = min(width, height) // 2 - 2
    lines = []
    for i in range(16):
        angle = math.radians(i * 22.5)
        x1 = to_pixel(cx + radius * math.cos(angle))
        y1 = to_pixel(cy - radius * math.sin(angle))
        lines.append((cx, cy, x1, y1))
    return lines


def pattern_fan(line_function):
    def pattern(img, scale):
        width, height = img.size
        ideal, errors = [], []
        for x0, y0, x1, y1 in fan_lines(width, height):
            ideal.append(("line", x0, y0, x1, y1))
            try:
                line_function(img, x0, y0, x1, y1, INK)
            except NotImplementedError:
                raise
            except Exception as error:
                errors.append(f"({x0},{y0})->({x1},{y1}) "
                              f"{type(error).__name__}: {error}")
        return ideal, errors
    return pattern


def scene_to_pixels(scene, scale):
    """Exact (unrounded) shapes of the scene in pixel coordinates."""
    ideal = []
    for shape in scene:
        if shape[0] == "line":
            _, x0, y0, x1, y1, _ = shape
            ideal.append(("line", x0 * scale, y0 * scale,
                          x1 * scale, y1 * scale))
        elif shape[0] == "polygon":
            ideal.append(("polygon",
                          [(x * scale, y * scale) for x, y in shape[1]]))
        elif shape[0] == "circle":
            _, cx, cy, r, _ = shape
            ideal.append(("circle", cx * scale, cy * scale, r * scale))
    return ideal


def pattern_scene(img, scale):
    render_scene(img, SCENE, scale)
    return scene_to_pixels(SCENE, scale), []


def pattern_circles(circle_function):
    def pattern(img, scale):
        ideal = []
        for cx, cy, r in CIRCLES:
            cx, cy, r = cx * scale, cy * scale, r * scale
            circle_function(img, cx, cy, r, INK)
            ideal.append(("circle", cx, cy, r))
        return ideal, []
    return pattern


PATTERNS = [
    ("Basic", lambda: pattern_fan(draw_line_basic)),
    ("DDA", lambda: pattern_fan(draw_line_dda)),
    ("Bresenham", lambda: pattern_fan(draw_line_bresenham)),
    ("Scene", lambda: pattern_scene),
    ("Circles", lambda: pattern_circles(fill_circle)),
    ("AA circles", lambda: pattern_circles(fill_circle_aa)),
]


def run_pattern(name, scale):
    """Draw one pattern on a fresh canvas. Returns (canvas, ideal, status)."""
    global pixel_count
    pattern = dict(PATTERNS)[name]()   # looked up now, so edits are used
    img = create_canvas(VIEWBOX_WIDTH * scale, VIEWBOX_HEIGHT * scale)
    pixel_count = 0
    try:
        ideal, errors = pattern(img, scale)
    except NotImplementedError as error:
        return img, [], f"{name}: not implemented yet ({error})"
    except Exception as error:   # show mistakes instead of a dead button
        return img, [], f"{name}: error - {type(error).__name__}: {error}"

    width, height = img.size
    status = (f"{name}: {width} x {height} px, "
              f"put_pixel() called {pixel_count}x")
    if errors:
        status += f", {len(errors)} shape(s) failed - first: {errors[0]}"
    return img, ideal, status


def compose_view(img, ideal, show_grid, show_ideal):
    """Magnify the canvas so every pixel is a square, add grid and overlay."""
    width, height = img.size
    zoom = max(1, min(MAX_VIEW_WIDTH // width, MAX_VIEW_HEIGHT // height))
    view = img.resize((width * zoom, height * zoom), Image.NEAREST)
    draw = ImageDraw.Draw(view)

    if show_grid and zoom >= 6:
        for x in range(width + 1):
            draw.line([(x * zoom, 0), (x * zoom, height * zoom)],
                      fill=GRID_COLOR)
        for y in range(height + 1):
            draw.line([(0, y * zoom), (width * zoom, y * zoom)],
                      fill=GRID_COLOR)

    if show_ideal and zoom >= 6:   # at 4x the overlay would hide the pixels
        def v(p):   # pixel coordinate -> view coordinate (pixel centre)
            return (p + 0.5) * zoom

        line_width = 2
        for shape in ideal:
            if shape[0] == "line":
                _, x0, y0, x1, y1 = shape
                draw.line([(v(x0), v(y0)), (v(x1), v(y1))],
                          fill=IDEAL_COLOR, width=line_width)
            elif shape[0] == "polygon":
                points = [(v(x), v(y)) for x, y in shape[1]]
                draw.line(points + points[:1], fill=IDEAL_COLOR,
                          width=line_width)
            elif shape[0] == "circle":
                _, cx, cy, r = shape
                draw.ellipse([v(cx) - r * zoom, v(cy) - r * zoom,
                              v(cx) + r * zoom, v(cy) + r * zoom],
                             outline=IDEAL_COLOR, width=line_width)
    return view


# ---------------------------------------------------------------------------
# Window (already done)
# ---------------------------------------------------------------------------

class App:
    """Window with the magnified canvas and one button per pattern."""

    def __init__(self, root):
        import tkinter as tk
        self.tk = tk
        self.root = root
        self.scale = 1
        self.pattern = None
        self.canvas = create_canvas(VIEWBOX_WIDTH, VIEWBOX_HEIGHT)
        self.ideal = []
        self.photo = None   # keep a reference, or Tk drops it
        self.show_grid = tk.BooleanVar(value=True)
        self.show_ideal = tk.BooleanVar(value=True)

        root.title("Rasterization")

        bar = tk.Frame(root)
        bar.pack(side=tk.TOP, fill=tk.X, padx=6, pady=6)
        for name, _ in PATTERNS:
            tk.Button(bar, text=name,
                      command=lambda n=name: self.draw(n)
                      ).pack(side=tk.LEFT, padx=2)
        tk.Button(bar, text="Save",
                  command=self.save).pack(side=tk.RIGHT, padx=2)

        bar2 = tk.Frame(root)
        bar2.pack(side=tk.TOP, fill=tk.X, padx=6)
        tk.Button(bar2, text="Resolution -",
                  command=lambda: self.change_scale(-1)).pack(side=tk.LEFT,
                                                              padx=2)
        tk.Button(bar2, text="Resolution +",
                  command=lambda: self.change_scale(+1)).pack(side=tk.LEFT,
                                                              padx=2)
        tk.Checkbutton(bar2, text="Grid", variable=self.show_grid,
                       command=self.refresh).pack(side=tk.LEFT, padx=8)
        tk.Checkbutton(bar2, text="Ideal", variable=self.show_ideal,
                       command=self.refresh).pack(side=tk.LEFT)

        self.image_label = tk.Label(root)
        self.image_label.pack(side=tk.TOP, padx=6, pady=6)

        self.status = tk.Label(root, anchor="w", text="", justify=tk.LEFT,
                               wraplength=MAX_VIEW_WIDTH)
        self.status.pack(side=tk.BOTTOM, fill=tk.X, padx=6, pady=4)

        self.refresh()
        self.set_status("Empty canvas 48 x 32 px - click a button "
                        "to draw a pattern")

    def set_status(self, text):
        self.status.configure(text=text)

    def draw(self, name):
        self.pattern = name
        self.canvas, self.ideal, status = run_pattern(name, self.scale)
        self.refresh()
        self.set_status(status)

    def change_scale(self, delta):
        self.scale = max(1, min(4, self.scale + delta))
        if self.pattern:
            self.draw(self.pattern)
        else:
            self.canvas = create_canvas(VIEWBOX_WIDTH * self.scale,
                                        VIEWBOX_HEIGHT * self.scale)
            self.refresh()
            w, h = self.canvas.size
            self.set_status(f"Empty canvas {w} x {h} px")

    def refresh(self):
        from PIL import ImageTk   # needs tkinter
        view = compose_view(self.canvas, self.ideal,
                            self.show_grid.get(), self.show_ideal.get())
        self.photo = ImageTk.PhotoImage(view)
        self.image_label.configure(image=self.photo)

    def save(self):
        os.makedirs("output", exist_ok=True)
        name = (self.pattern or "empty").lower().replace(" ", "_")
        path = os.path.join("output", f"{name}_{self.scale}x.png")
        compose_view(self.canvas, self.ideal, self.show_grid.get(),
                     self.show_ideal.get()).save(path)
        self.set_status(f"Saved to {path}")


def main():
    try:
        import tkinter as tk
    except ModuleNotFoundError:
        print("Error: tkinter is not available in this Python installation.")
        print("On Windows/macOS reinstall Python from python.org "
              "(tick 'tcl/tk').")
        print("On Debian/Ubuntu run: sudo apt install python3-tk")
        sys.exit(1)

    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
