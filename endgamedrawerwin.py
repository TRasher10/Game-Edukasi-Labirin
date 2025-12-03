import cairo
import math
import os
import random

ASSETS_PATH = r"D:\COLLEGE LIFE\SEMESTER 3\GRAFIKA KOMPUTER\PROJECT\Game-Edukasi-Labirin\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)

def endgamewin() :
    # Ukuran canvas
    WIDTH, HEIGHT = 800, 400

    # Buat surface dan context
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
    ctx = cairo.Context(surface)

    # Langit 
    ctx.rectangle(0, 0, WIDTH, HEIGHT)
    ctx.set_source_rgb(0.5, 0.8, 1)  
    ctx.fill()

    # Tanah Hijau
    ctx.rectangle(0, 320, WIDTH, HEIGHT-320) # x = 0, y = 350, w = 800, h = 50 
    ctx.set_source_rgb(0.2, 0.6, 0.2)
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.stroke()

    # Tanah
    ctx.rectangle(0, 340, WIDTH, HEIGHT-340) # x = 0, y = 340, w = 800, h = 60 
    ctx.set_source_rgb(0.2, 0.2, 0.2)
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.stroke()
    
    GROUND_Y = 340
    for _ in range(800):
        x = random.randint(0, WIDTH)
        y = random.randint(GROUND_Y, HEIGHT)

        r = random.uniform(1.5, 2)  # lebih besar biar keliatan
        ctx.set_source_rgba(0.1, 0.08, 0.05, 0.45)  # lebih gelap dan lebih solid
        ctx.arc(x, y, r, 0, 6.28)
        ctx.fill()


    # Pohon
    def pohon(ctx, x, y, scale=1.0):
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(scale, scale)

        # Batang
        ctx.set_source_rgb(0.45, 0.25, 0.1)
        ctx.rectangle(-12, 0, 24, 100)
        ctx.fill()

        # Daun – kumpulan lingkaran
        ctx.set_source_rgb(0.0, 0.65, 0.0)

        circles = [
            (0, -20, 35),
            (-30, -10, 28),
            (30, -10, 28),
            (-15, -35, 25),
            (15, -35, 25),
            (0, -50, 30),
        ]

        for cx, cy, r in circles:
            ctx.arc(cx, cy, r, 0, 2*math.pi)
            ctx.fill()

        ctx.restore()

    pohon(ctx, 80, HEIGHT-170, 1.1)
    pohon(ctx, 720, HEIGHT-170, 1.1)
    pohon(ctx, 670, HEIGHT-150, 0.9)
    pohon(ctx, 130, HEIGHT-140, 0.8)


    def draw_pixel_text(ctx, text, x, y, scale, r, g, b, outline_color=None):
        pixel_font = {
            'Y': [
                [1,0,0,0,1],
                [1,0,0,0,1],
                [0,1,0,1,0],
                [0,0,1,0,0],
                [0,0,1,0,0],
                [0,0,1,0,0],
            ],
            'O': [
                [0,1,1,1,0],
                [1,0,0,0,1],
                [1,0,0,0,1],
                [1,0,0,0,1],
                [0,1,1,1,0],
            ],
            'U': [
                [1,0,0,0,1],
                [1,0,0,0,1],
                [1,0,0,0,1],
                [1,0,0,0,1],
                [0,1,1,1,0],
            ],
            'W': [
                [1,0,0,0,1],
                [1,0,0,0,1],
                [1,0,1,0,1],
                [1,0,1,0,1],
                [0,1,0,1,0],
            ],
            'I': [
                [1,1,1,1,1],
                [0,0,1,0,0],
                [0,0,1,0,0],
                [0,0,1,0,0],
                [1,1,1,1,1],
            ],
            'N': [
                [1,0,0,0,1],
                [1,1,0,0,1],
                [1,0,1,0,1],
                [1,0,0,1,1],
                [1,0,0,0,1],
            ],
            ' ': [
                [0,0,0,0,0],
                [0,0,0,0,0],
                [0,0,0,0,0],
                [0,0,0,0,0],
                [0,0,0,0,0],
            ],
        }
        
        current_x = x
        for char in text.upper():
            if char in pixel_font:
                pattern = pixel_font[char]
                for row_idx, row in enumerate(pattern):
                    for col_idx, pixel in enumerate(row):
                        if pixel:
                            px = current_x + col_idx * scale
                            py = y + row_idx * scale

                            # Outline
                            if outline_color:
                                ctx.set_source_rgb(*outline_color)
                                ctx.rectangle(px - scale, py - scale, scale * 3, scale * 3)
                                ctx.fill()

                            ctx.set_source_rgb(r, g, b)
                            ctx.rectangle(px, py, scale, scale)
                            ctx.fill()

                current_x += 6 * scale
                
    text_y = 130

    # Shadow
    draw_pixel_text(ctx, "YOU WIN", 200, text_y + 6, 10, 0.6, 0.3, 0)

    # Outline gelap
    draw_pixel_text(ctx, "YOU WIN", 198, text_y + 4, 10, 0.7, 0.4, 0.1)

    # Teks utama (kuning)
    draw_pixel_text(ctx, "YOU WIN", 196, text_y, 10, 1, 0.7, 0.1)

    # Highlight
    draw_pixel_text(ctx, "YOU WIN", 194, text_y - 2, 10, 1, 0.9, 0.3)
    
    # Teks ESC
    ctx.set_source_rgb(1, 1, 1)
    ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(WIDTH - 520, 290)
    ctx.show_text("Tekan ESC untuk kembali ke main menu")

    # Awan
    def awan(x, y, scale=1):
        ctx.move_to(x, y)  
        # Membuat 4 garis yang membentuk awan 
        ctx.curve_to(x - 20*scale, y - 30*scale, x + 30*scale, y - 50*scale, x + 60*scale, y - 20*scale) # Garis / Lengkungan 1 dari kiri
        ctx.curve_to(x + 90*scale, y - 50*scale, x + 130*scale, y - 20*scale, x + 120*scale, y + 10*scale) # Garis / Lengkungan 2 dari kiri
        ctx.curve_to(x + 150*scale, y + 20*scale, x + 130*scale, y + 50*scale, x + 90*scale, y + 40*scale) # Garis / Lengkungan 3 dari kiri
        ctx.curve_to(x + 60*scale, y + 60*scale, x + 20*scale, y + 40*scale, x, y) # Garis / Lengkungan 4 dari kiri
        ctx.close_path()
        
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill_preserve()
        
    awan(80, 80, 0.6)
    awan(30, 70, 0.8)
    awan(100, 60, 1.0)
    awan(600, 50, 0.7)
    awan(640, 60, 0.5)
    awan(700, 80, 0.9)

    output_path = os.path.join(ASSETS_PATH, "endgamewin.png")
    surface.write_to_png(output_path)
    print ("berhasil")
    

if __name__ == "__main__" :
    endgamewin()