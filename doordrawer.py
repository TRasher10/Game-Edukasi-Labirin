import cairo
import os
import math

ASSETS_PATH = r"E:\Semester 3\Grafkom\Projek_Grafkom\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)

def create_door_closed(size=500):
    path = os.path.join(ASSETS_PATH, "door_closed.png")
    data = bytearray(size * size * 4)
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)
    
    # Background transparan
    ctx.set_source_rgba(0, 0, 0, 0)
    ctx.paint()
    
    # Warna kayu cokelat
    wood_color = (0.71, 0.55, 0.40)
    dark_wood = (0.60, 0.45, 0.30)
    
    # Gambar bentuk pintu melengkung 
    ctx.save()
    # Body pintu persegi
    ctx.rectangle(100, 150, 300, 350)
    ctx.set_source_rgb(*wood_color)
    ctx.fill()
    
    # Bagian atas melengkung
    ctx.arc(250, 150, 150, math.pi, 0)
    ctx.line_to(400, 150)
    ctx.line_to(100, 150)
    ctx.close_path()
    ctx.set_source_rgb(*wood_color)
    ctx.fill()
    ctx.restore()
    
    # Border gelap pintu
    ctx.set_line_width(8)
    ctx.set_source_rgb(*dark_wood)
    ctx.rectangle(100, 150, 300, 350)
    ctx.stroke()
    ctx.arc(250, 150, 150, math.pi, 0)
    ctx.stroke()
    
    # Gambar papan kayu vertikal
    ctx.set_line_width(3)
    ctx.set_source_rgb(*dark_wood)
    for x in range(120, 380, 25):
        ctx.move_to(x, 160)
        ctx.line_to(x, 500)
        ctx.stroke()
    
    # Gambar papan lengkung di bagian atas
    num_lines = 12
    for i in range(num_lines):
        angle = math.pi * i / (num_lines - 1)
        x = 250 + 140 * math.cos(angle)
        y = 150 - 140 * math.sin(angle)
        x2 = 250 + 150 * math.cos(angle)
        y2 = 150 - 150 * math.sin(angle)
        ctx.move_to(x2, y2)
        ctx.line_to(x, y)
        ctx.stroke()
    
    # Engsel besi atas
    ctx.set_source_rgb(0.2, 0.2, 0.2)
    ctx.set_line_width(12)
    ctx.move_to(120, 230)
    ctx.line_to(380, 230)
    ctx.stroke()
    
    # Detail engsel
    for x_pos in [140, 250, 360]:
        ctx.arc(x_pos, 230, 6, 0, 2*math.pi)
        ctx.fill()
    
    # Engsel besi bawah
    ctx.set_line_width(12)
    ctx.move_to(120, 420)
    ctx.line_to(380, 420)
    ctx.stroke()
    
    # Detail engsel bawah
    for x_pos in [140, 250, 360]:
        ctx.arc(x_pos, 420, 6, 0, 2*math.pi)
        ctx.fill()
    
    # Handle/ring pintu (kiri tengah)
    ctx.set_source_rgb(0.15, 0.15, 0.15)
    ctx.arc(150, 340, 15, 0, 2*math.pi)
    ctx.fill()
    ctx.set_line_width(4)
    ctx.arc(150, 340, 20, 0, 2*math.pi)
    ctx.stroke()
    
    surf.write_to_png(path)
    print(f"Door closed saved: {path}")

def create_door_open(size=500):
    path = os.path.join(ASSETS_PATH, "door_open.png")
    data = bytearray(size * size * 4)
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, size, size)
    ctx = cairo.Context(surf)

    # Pintu terbuka
    ctx.set_source_rgb(1.0, 0.1, 0.1)
    ctx.move_to(0, 0)
    ctx.line_to(size*0.55, size*0.15)
    ctx.line_to(size*0.55, size*0.85)
    ctx.line_to(0, size)
    ctx.close_path()
    ctx.fill()

    # Centang putih
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(50)
    ctx.move_to(size//2 - 80, size//2 + 30)
    ctx.line_to(size//2 - 20, size//2 + 90)
    ctx.line_to(size//2 + 100, size//2 - 90)
    ctx.stroke()

    # Outline putih
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(35)
    ctx.rectangle(0, 0, size, size)
    ctx.stroke()

    surf.write_to_png(path)
    print(f"Door open saved: {path}")

if __name__ == "__main__":
    create_door_closed()
    create_door_open()