import cairo
import os
import math

ASSETS_PATH = r"D:\COLLEGE LIFE\SEMESTER 3\GRAFIKA KOMPUTER\PROJECT\Game-Edukasi-Labirin\assets"

os.makedirs(ASSETS_PATH, exist_ok=True)

def create_floor(size=180):
    path = os.path.join(ASSETS_PATH, "floor.png")
    data = bytearray(size * size * 4)
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)

    # Base tanah coklat
    ctx.set_source_rgb(0.36, 0.26, 0.19)
    ctx.rectangle(0, 0, size, size)
    ctx.fill()

    # Noise tanah 
    import random
    for _ in range(500):
        x = random.randint(0, size)
        y = random.randint(0, size)
        r = random.uniform(0.02, 0.04)
        ctx.set_source_rgba(0.2, 0.15, 0.1, 0.3)
        ctx.arc(x, y, r * size, 0, 6.28)
        ctx.fill()

    surf.write_to_png(path)
    print(f"Floor (tanah) saved: {path}")

def create_wall(size=180):
    path = os.path.join(ASSETS_PATH, "wall.png")
    data = bytearray(size * size * 4)
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)

    # Background hijau rumput
    ctx.set_source_rgb(0.05, 0.45, 0.05)
    ctx.rectangle(0, 0, size, size)
    ctx.fill()

    # Fungsi rumput
    def rumput(x, y):
        ctx.move_to(x, y)
        ctx.curve_to(x - 50, y - 50, x + 20, y - 40, x + 25, y - 30)
        ctx.curve_to(x + 25, y - 30, x + 20, y - 80, x + 50, y - 30)
        ctx.curve_to(x + 50, y - 30, x + 70, y - 100, x + 80, y - 30)
        ctx.curve_to(x + 80, y - 30, x + 130, y - 60, x + 100, y)
        ctx.close_path()

        ctx.set_source_rgb(0, 0.6, 0.1)
        ctx.fill_preserve()

        ctx.set_source_rgb(0, 0, 0)
        ctx.stroke()

    # Generate rumput berulang
    spacing = 90
    for y in range(size - 20, -40, -spacing):
        for x in range(-20, size + 40, spacing):
            rumput(x, y)

    surf.write_to_png(path)
    print(f"Wall (rumput) saved: {path}")

def create_goal(size=180):
    path = os.path.join(ASSETS_PATH, "goal.png")
    data = bytearray(size * size * 4)
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)

    ctx.set_source_rgb(0.0, 0.7, 0.3)
    ctx.rectangle(0, 0, size, size)
    ctx.fill()

    for i in range(5):
        alpha = 0.15 * (5 - i)
        radius = size * 0.3 + i * 15
        ctx.set_source_rgba(0.0, 1.0, 0.4, alpha)
        ctx.arc(size//2, size//2, radius, 0, 2*math.pi)
        ctx.fill()

    ctx.select_font_face("Arial", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(60)
    ctx.set_source_rgb(1, 1, 0)
    text = "GOAL"
    xb, yb, w, h = ctx.text_extents(text)[:4]
    ctx.move_to(size//2 - w/2 - xb, size//2 + h/2 - yb)
    ctx.show_text(text)

    surf.write_to_png(path)
    print(f"Goal saved: {path}")

if __name__ == "__main__":
    create_floor()
    create_wall()
    create_goal()