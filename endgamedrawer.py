import cairo
import math
import os

ASSETS_PATH = "D:\\COLLEGE LIFE\\SEMESTER 3\\GRAFIKA KOMPUTER\\PROJECT\\Game-Edukasi-Labirin\\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)

# Ukuran canvas
WIDTH, HEIGHT = 800, 400

def draw_pixel_text(ctx, text, x, y, scale, r, g, b, outline_color=None):
    # Font matrix untuk pixel style (5x7 untuk setiap karakter)
    pixel_font = {
        'G': [[0,1,1,1,0],[1,0,0,0,1],[1,0,0,0,0],[1,0,1,1,1],[1,0,0,0,1],[1,0,0,0,1],[0,1,1,1,0]],
        'A': [[0,1,1,1,0],[1,0,0,0,1],[1,0,0,0,1],[1,1,1,1,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1]],
        'M': [[1,0,0,0,1],[1,1,0,1,1],[1,0,1,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1]],
        'E': [[1,1,1,1,1],[1,0,0,0,0],[1,0,0,0,0],[1,1,1,1,0],[1,0,0,0,0],[1,0,0,0,0],[1,1,1,1,1]],
        'O': [[0,1,1,1,0],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[0,1,1,1,0]],
        'V': [[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[0,1,0,1,0],[0,1,0,1,0],[0,0,1,0,0]],
        'R': [[1,1,1,1,0],[1,0,0,0,1],[1,0,0,0,1],[1,1,1,1,0],[1,0,1,0,0],[1,0,0,1,0],[1,0,0,0,1]],
        'T': [[1,1,1,1,1],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0]],
        'Y': [[1,0,0,0,1],[1,0,0,0,1],[0,1,0,1,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0]],
        'S': [[0,1,1,1,0],[1,0,0,0,1],[1,0,0,0,0],[0,1,1,1,0],[0,0,0,0,1],[1,0,0,0,1],[0,1,1,1,0]],
        'N': [[1,0,0,0,1],[1,1,0,0,1],[1,0,1,0,1],[1,0,0,1,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1]],
        'I': [[1,1,1,1,1],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[1,1,1,1,1]],
        '?': [[0,1,1,1,0],[1,0,0,0,1],[0,0,0,0,1],[0,0,0,1,0],[0,0,1,0,0],[0,0,0,0,0],[0,0,1,0,0]],
        ' ': [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]],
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
                        
                        # Gambar outline jika ada
                        if outline_color:
                            ctx.set_source_rgb(*outline_color)
                            ctx.rectangle(px - scale, py - scale, scale * 3, scale * 3)
                            ctx.fill()
                        
                        # Gambar pixel utama
                        ctx.set_source_rgb(r, g, b)
                        ctx.rectangle(px, py, scale, scale)
                        ctx.fill()
            current_x += 6 * scale  # Spasi antar karakter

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

def awan(ctx, x, y, scale=1):
    ctx.move_to(x, y)  
    # Membuat 4 garis yang membentuk awan 
    ctx.curve_to(x - 20*scale, y - 30*scale, x + 30*scale, y - 50*scale, x + 60*scale, y - 20*scale)
    ctx.curve_to(x + 90*scale, y - 50*scale, x + 130*scale, y - 20*scale, x + 120*scale, y + 10*scale)
    ctx.curve_to(x + 150*scale, y + 20*scale, x + 130*scale, y + 50*scale, x + 90*scale, y + 40*scale)
    ctx.curve_to(x + 60*scale, y + 60*scale, x + 20*scale, y + 40*scale, x, y)
    ctx.close_path()
    
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill_preserve()

def draw_background(ctx):
    """Menggambar background yang sama untuk kedua versi"""
    # Langit 
    ctx.rectangle(0, 0, WIDTH, HEIGHT)
    ctx.set_source_rgb(0.5, 0.8, 1)  
    ctx.fill()

    # Tanah Hijau
    ctx.rectangle(0, 320, WIDTH, HEIGHT-320)
    ctx.set_source_rgb(0.2, 0.6, 0.2)
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.stroke()

    # Tanah
    ctx.rectangle(0, 340, WIDTH, HEIGHT-340)
    ctx.set_source_rgb(0.2, 0.2, 0.2)
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.stroke()

    # Pohon
    pohon(ctx, 80, HEIGHT-170, 1.1)
    pohon(ctx, 720, HEIGHT-170, 1.1)
    pohon(ctx, 670, HEIGHT-150, 0.9)
    pohon(ctx, 130, HEIGHT-140, 0.8)


    # Teks "GAME OVER" dengan efek 3D
    text_y = 100
    # Shadow
    draw_pixel_text(ctx, "GAME OVER", 245, text_y + 6, 6, 0.6, 0.3, 0)
    # Outline gelap
    draw_pixel_text(ctx, "GAME OVER", 242, text_y + 4, 6, 0.7, 0.4, 0.1)
    # Teks utama (kuning-orange)
    draw_pixel_text(ctx, "GAME OVER", 239, text_y, 6, 1, 0.7, 0.1)
    # Highlight
    draw_pixel_text(ctx, "GAME OVER", 236, text_y - 2, 6, 1, 0.9, 0.3)

    # Try Again? 
    ctx.set_source_rgb(1, 1, 1)
    ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(25)
    ctx.move_to(310, 200)
    ctx.show_text("TRY AGAIN?")

    # Awan
    awan(ctx, 80, 80, 0.6)
    awan(ctx, 30, 70, 0.8)
    awan(ctx, 100, 60, 1.0)
    awan(ctx, 600, 50, 0.7)
    awan(ctx, 640, 60, 0.5)
    awan(ctx, 700, 80, 0.9)
    
def draw_menu_options(ctx, arrow_on_yes=True):
    """Menggambar opsi menu dengan arrow pada pilihan yang dipilih"""
    ctx.select_font_face("monospace", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(25)
    
    if arrow_on_yes:
        # Arrow di YES (kuning)
        ctx.set_source_rgb(1, 0.9, 0)
        ctx.move_to(340, 240)
        ctx.show_text("> YES")
        
        # NO tanpa arrow (putih)
        ctx.set_source_rgb(1, 1, 1)
        ctx.move_to(369, 270)
        ctx.show_text("NO")
    else:
        # YES tanpa arrow (putih)
        ctx.set_source_rgb(1, 1, 1)
        ctx.move_to(369, 240)
        ctx.show_text("YES")
        
        # Arrow di NO (kuning)
        ctx.set_source_rgb(1, 0.9, 0)
        ctx.move_to(340, 270)
        ctx.show_text("> NO")

# ========== VERSI 1: Arrow di YES ==========
surface_yes = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx_yes = cairo.Context(surface_yes)

draw_background(ctx_yes)
draw_menu_options(ctx_yes, arrow_on_yes=True)

output_path_yes = os.path.join(ASSETS_PATH, "endgame_yes.png")
surface_yes.write_to_png(output_path_yes)

# ========== VERSI 2: Arrow di NO ==========
surface_no = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx_no = cairo.Context(surface_no)

draw_background(ctx_no)
draw_menu_options(ctx_no, arrow_on_yes=False)

output_path_no = os.path.join(ASSETS_PATH, "endgame_no.png")
surface_no.write_to_png(output_path_no)