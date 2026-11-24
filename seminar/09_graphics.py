"""
Exercise: Your own image filters using pixel loops
==================================================
Computer graphics - IT seminar

Goal: understand that filters in graphics editors are just arithmetic on
pixel values. Pillow is used ONLY to load, save and display the image.
You write the filters yourself with loops - do not use ImageOps,
ImageFilter, numpy or any other ready-made image functions.

Usage:
    python graphics.py photo.jpg

The image path is required. The program opens its own window that shows
the loaded image. Buttons at the top apply your filters; filters you have
not implemented yet show a message in the status bar. The "Save" button
stores the currently displayed image to the "output/" folder.

Tip: pure Python loops are slow, so start with a small photo
(for example 800 x 600 px). The blur filter is the slowest one.

Setup (one time):
    pip install pillow
    # or, if pip is not found / belongs to another Python:
    python -m pip install pillow

A pixel is a triple (R, G, B); each value is an integer from 0 to 255.
"""

import os
import sys

try:
    from PIL import Image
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

try:
    import tkinter as tk
except ModuleNotFoundError:
    print("Error: tkinter is not available in this Python installation.")
    print("On Windows/macOS reinstall Python from python.org (tick 'tcl/tk').")
    print("On Debian/Ubuntu run: sudo apt install python3-tk")
    sys.exit(1)

from PIL import ImageTk  # needs tkinter, so it is imported after it


MAX_VIEW_WIDTH = 1000   # the image is scaled down to fit this area
MAX_VIEW_HEIGHT = 650   # (display only - the filters work on the full image)


# ---------------------------------------------------------------------------
# Helper functions (already done - you do not need to change them)
# ---------------------------------------------------------------------------

def load_image(path):
    """Load an image and convert it to RGB (drops any alpha channel)."""
    try:
        return Image.open(path).convert("RGB")
    except FileNotFoundError:
        print(f"Error: file '{path}' was not found.")
        sys.exit(1)
    except OSError as error:
        print(f"Error: '{path}' cannot be opened as an image ({error}).")
        sys.exit(1)


def create_blank(width, height):
    """Create a new black image of the given size."""
    return Image.new("RGB", (width, height))


def clamp(value):
    """Round a value and limit it to the range 0-255.

    Use it wherever a calculation can leave this range (e.g. brightening).
    """
    return max(0, min(255, int(round(value))))


# ---------------------------------------------------------------------------
# Filters - your work starts here
# Pattern: visit every pixel, compute the new pixel, write it to the output.
# A filter must NOT modify the input image; always return a new one.
# ---------------------------------------------------------------------------

def example_copy(img):
    """Example loop skeleton: copies the image pixel by pixel (no change)."""
    width, height = img.size
    result = create_blank(width, height)
    src = img.load()
    dst = result.load()

    for y in range(height):
        for x in range(width):
            r, g, b = src[x, y]
            dst[x, y] = (r, g, b)

    return result


def negative(img):
    """1) Negative: replace each channel with 255 - value."""
    # TODO: follow the pattern in example_copy()
    raise NotImplementedError("Implement negative()")


def grayscale(img):
    """2) Grayscale: gray = 0.299*R + 0.587*G + 0.114*B

    Use the result for all three channels: (gray, gray, gray).
    Think about it: why are the weights not equal (1/3 each)?
    """
    # TODO
    raise NotImplementedError("Implement grayscale()")


def brighten(img, amount=40):
    """3) Brighten: add 'amount' to each channel and clip at 255.

    Use clamp().
    Think about it: what would happen without clipping? What is 300 in 8 bits?
    """
    # TODO
    raise NotImplementedError("Implement brighten()")


def swap_red_blue(img):
    """4) Channel swap: the new pixel is (B, G, R) instead of (R, G, B)."""
    # TODO
    raise NotImplementedError("Implement swap_red_blue()")


def blur(img):
    """5) BONUS - blur: each pixel = average of its 3x3 neighbourhood.

    Hints:
      - average each channel (R, G, B) separately,
      - pixels on the border do not have all 8 neighbours: average only
        the neighbours that exist (check the bounds),
      - round the result and use clamp().
    Think about it: what would a 5x5 neighbourhood change?
    """
    # TODO
    raise NotImplementedError("Implement blur()")


# ---------------------------------------------------------------------------
# Window (already done)
# ---------------------------------------------------------------------------

FILTERS = [
    ("Negative", negative),
    ("Grayscale", grayscale),
    ("Brighten", brighten),
    ("Swap R/B", swap_red_blue),
    ("Blur", blur),
]


class App:
    """Window with the image and one button per filter."""

    def __init__(self, root, original, title):
        self.root = root
        self.original = original
        self.current = original          # full-size image currently shown
        self.current_name = "original"
        self.cache = {}                  # filter name -> result image
        self.photo = None                # keep a reference, or Tk drops it

        root.title(f"Image filters - {title}")

        bar = tk.Frame(root)
        bar.pack(side=tk.TOP, fill=tk.X, padx=6, pady=6)

        tk.Button(bar, text="Original",
                  command=self.reset).pack(side=tk.LEFT, padx=2)
        for name, function in FILTERS:
            tk.Button(bar, text=name,
                      command=lambda n=name, f=function: self.apply(n, f)
                      ).pack(side=tk.LEFT, padx=2)
        tk.Button(bar, text="Save",
                  command=self.save).pack(side=tk.RIGHT, padx=2)

        self.image_label = tk.Label(root)
        self.image_label.pack(side=tk.TOP, padx=6, pady=6)

        self.status = tk.Label(root, anchor="w", text="")
        self.status.pack(side=tk.BOTTOM, fill=tk.X, padx=6, pady=4)

        self.show_original()

    def display(self, img, name):
        """Show an image in the window (scaled down to fit, display only)."""
        self.current = img
        self.current_name = name

        view = img.copy()
        view.thumbnail((MAX_VIEW_WIDTH, MAX_VIEW_HEIGHT))
        self.photo = ImageTk.PhotoImage(view)
        self.image_label.configure(image=self.photo)

    def set_status(self, text):
        self.status.configure(text=text)
        self.root.update_idletasks()

    def show_original(self):
        w, h = self.original.size
        self.display(self.original, "original")
        self.set_status(f"Original - {w} x {h} px")

    def reset(self):
        """Throw away all computed results and show the original again.

        Filters always work on the original image (never on a previous
        result), so there is nothing to undo - only the cache is cleared.
        The next click on a filter button computes that filter again.
        """
        self.cache.clear()
        self.show_original()
        self.set_status("All changes reset - original image shown")

    def apply(self, name, function):
        if name in self.cache:
            self.display(self.cache[name], name)
            self.set_status(f"{name} (cached)")
            return

        self.set_status(f"{name}: processing...")
        try:
            result = function(self.original)
        except NotImplementedError:
            self.set_status(f"{name}: not implemented yet - edit graphics.py")
            return
        except Exception as error:   # show mistakes instead of a dead button
            self.set_status(f"{name}: error - {type(error).__name__}: {error}")
            return

        self.cache[name] = result
        self.display(result, name)
        self.set_status(f"{name}: done")

    def save(self):
        os.makedirs("output", exist_ok=True)
        file_name = self.current_name.lower().replace(" ", "_").replace("/", "")
        path = os.path.join("output", file_name + ".png")
        self.current.save(path)
        self.set_status(f"Saved to {path}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python graphics.py <image>")
        print("Example: python graphics.py photo.jpg")
        sys.exit(1)

    path = sys.argv[1]
    original = load_image(path)
    print(f"Loaded: {original.size[0]} x {original.size[1]} px")

    root = tk.Tk()
    App(root, original, os.path.basename(path))
    root.mainloop()


if __name__ == "__main__":
    main()
