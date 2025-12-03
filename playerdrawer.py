import cairo
import math
import os

ASSETS_PATH = r"D:\COLLEGE LIFE\SEMESTER 3\GRAFIKA KOMPUTER\PROJECT\Game-Edukasi-Labirin\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)

def draw_star(ctx, cx, cy, outer_radius, inner_radius):
    """Menggambar bintang 5 sudut"""
    points = 5
    ctx.save()
    ctx.translate(cx, cy)
    
    for i in range(points * 2):
        angle = math.pi * i / points - math.pi / 2
        radius = outer_radius if i % 2 == 0 else inner_radius
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        
        if i == 0:
            ctx.move_to(x, y)
        else:
            ctx.line_to(x, y)
    
    ctx.close_path()
    ctx.fill()
    ctx.restore()

def draw_robot(ctx, cx, cy, direction="front", frame=0, scale=1.0, idle_bounce=0):
    ctx.save()
    ctx.translate(cx, cy + idle_bounce) 
    ctx.scale(scale, scale)
    
    # Hitung offset kaki untuk animasi berjalan
    leg_offset = 5 if frame == 1 else -5
    
    # ========== VIEW SAMPING KIRI ==========
    if direction == "left":
        # Antena (side view)
        ctx.set_source_rgb(0.2, 0.6, 0.8)
        ctx.rectangle(-3, -80, 6, 20)
        ctx.fill()
        ctx.arc(0, -80, 7, 0, 2*math.pi)
        ctx.set_source_rgb(0.3, 0.7, 0.9)
        ctx.fill()
        
        # Kepala (lebih tipis - side view)
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-20, -60, 40, 55)
        ctx.fill()
        
        # Mata samping (1 mata terlihat)
        ctx.set_source_rgb(0, 0, 0)
        ctx.arc(8, -42, 6, 0, 2*math.pi)
        ctx.fill()
        
        # Mulut samping
        ctx.set_line_width(1)
        ctx.set_source_rgb(0, 0, 0)
        ctx.move_to(5, -25)
        ctx.line_to(15, -28)
        ctx.stroke()
        
        # Badan (side view - lebih tipis)
        ctx.set_source_rgb(0.2, 0.5, 0.9)
        ctx.rectangle(-25, -5, 50, 60)
        ctx.fill()
        
        # Bintang di badan
        ctx.set_source_rgb(1, 0.8, 0.1)
        draw_star(ctx, 0, 24, 15, 5)
        
        # Lengan (hanya 1 lengan terlihat di depan)
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(-28, 10, 7, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-33, 15, 10, 28)
        ctx.fill()
        
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(-28, 43, 6, 0, 2*math.pi)
        ctx.fill()
        
        # Kaki (side view - posisi depth)
        # Kaki belakang (lebih gelap)
        ctx.set_source_rgb(0.25, 0.65, 0.25)
        ctx.arc(8, 61, 6, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(0.85, 0.7, 0.15)
        ctx.rectangle(2, 65 - leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.75, 0.15, 0.25)
        ctx.rectangle(0, 88 - leg_offset, 16, 12)
        ctx.fill()
        
        # Kaki depan (lebih terang)
        ctx.set_source_rgb(0.3, 0.8, 0.3)
        ctx.arc(-8, 61, 6, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-14, 65 + leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.9, 0.2, 0.3)
        ctx.rectangle(-16, 88 + leg_offset, 16, 12)
        ctx.fill()
    
    # ========== VIEW SAMPING KANAN ==========
    elif direction == "right":
        # Antena (side view)
        ctx.set_source_rgb(0.2, 0.6, 0.8)
        ctx.rectangle(-3, -80, 6, 20)
        ctx.fill()
        ctx.arc(0, -80, 7, 0, 2*math.pi)
        ctx.set_source_rgb(0.3, 0.7, 0.9)
        ctx.fill()
        
        # Kepala (side view)
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-20, -60, 40, 55)
        ctx.fill()
        
        # Mata samping (1 mata terlihat)
        ctx.set_source_rgb(0, 0, 0)
        ctx.arc(-8, -42, 6, 0, 2*math.pi)
        ctx.fill()
        
        # Mulut samping
        ctx.set_line_width(1)
        ctx.set_source_rgb(0, 0, 0)
        ctx.move_to(-5, -25)
        ctx.line_to(-15, -28)
        ctx.stroke()
        
        # Badan (side view)
        ctx.set_source_rgb(0.2, 0.5, 0.9)
        ctx.rectangle(-25, -5, 50, 60)
        ctx.fill()
        
        # Bintang di badan
        ctx.set_source_rgb(1, 0.8, 0.1)
        draw_star(ctx, 0, 24, 15, 5)
        
        # Lengan (hanya 1 lengan terlihat di depan)
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(28, 10, 7, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(23, 15, 10, 28)
        ctx.fill()
        
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(28, 43, 6, 0, 2*math.pi)
        ctx.fill()
        
        # Kaki (side view)
        # Kaki belakang 
        ctx.set_source_rgb(0.25, 0.65, 0.25)
        ctx.arc(-8, 61, 6, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(0.85, 0.7, 0.15)
        ctx.rectangle(-14, 65 - leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.75, 0.15, 0.25)
        ctx.rectangle(-16, 88 - leg_offset, 16, 12)
        ctx.fill()
        
        # Kaki depan
        ctx.set_source_rgb(0.3, 0.8, 0.3)
        ctx.arc(8, 61, 6, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(2, 65 + leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.9, 0.2, 0.3)
        ctx.rectangle(0, 88 + leg_offset, 16, 12)
        ctx.fill()
    
    # VIEW DEPAN/BELAKANG/IDLE
    else:
        # ANTENA 
        ctx.set_source_rgb(0.2, 0.6, 0.8)
        ctx.rectangle(-3, -80, 6, 20)
        ctx.fill()
        ctx.arc(0, -80, 7, 0, 2*math.pi)
        ctx.set_source_rgb(0.3, 0.7, 0.9)
        ctx.fill()
        
        # KEPALA 
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-30, -60, 65, 55)
        ctx.fill()
        
        # MATA & MULUT 
        if direction == "front" or direction == "idle":
            # Mata depan
            ctx.set_source_rgb(0, 0, 0)
            ctx.arc(-12, -42, 6, 0, 2*math.pi)
            ctx.fill()
            ctx.arc(17, -42, 6, 0, 2*math.pi)
            ctx.fill()
            
            # Mulut senyum
            ctx.set_line_width(1)
            ctx.set_source_rgb(1, 0.3, 0.5)
            ctx.arc(3, -25, 12, 0, math.pi)
            ctx.fill_preserve()
            ctx.set_source_rgb(0, 0, 0)
            ctx.stroke()
            ctx.move_to(15, -25)
            ctx.line_to(-9, -25)
            ctx.stroke()
            
        elif direction == "back":
            # Mata belakang
            ctx.set_source_rgb(0.5, 0.5, 0.5)
            ctx.arc(-15, -40, 3, 0, 2*math.pi)
            ctx.fill()
            ctx.arc(20, -40, 3, 0, 2*math.pi)
            ctx.fill()
        
        # BADAN
        ctx.set_source_rgb(0.2, 0.5, 0.9)
        ctx.rectangle(-37, -5, 78, 60)
        ctx.fill()
        
        # Bintang di badan
        ctx.set_source_rgb(1, 0.8, 0.1)
        draw_star(ctx, 2, 24, 18, 6)
        
        # Lengan kiri
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(-40, 3, 8, 0, 2*math.pi)
        ctx.fill()
        
        ctx.save()
        x, y, w, h = -60, 4, 10, 35
        cx_arm, cy_arm = x + w/2, y + h/2
        ctx.translate(cx_arm, cy_arm)
        ctx.rotate(math.radians(40))
        ctx.translate(-cx_arm, -cy_arm)
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(x, y, w, h)
        ctx.fill()
        ctx.restore()
        
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(-68, 37, 8, 0, 2*math.pi)
        ctx.fill()
        
        # Lengan kanan
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(43, 3, 8, 0, 2*math.pi)
        ctx.fill()
        
        ctx.save()
        x, y, w, h = 53, 4, 10, 35
        cx_arm, cy_arm = x + w/2, y + h/2
        ctx.translate(cx_arm, cy_arm)
        ctx.rotate(math.radians(-40))
        ctx.translate(-cx_arm, -cy_arm)
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(x, y, w, h)
        ctx.fill()
        ctx.restore()
        
        ctx.set_source_rgb(0.2, 1, 0.5)
        ctx.arc(70, 37, 8, 0, 2*math.pi)
        ctx.fill()
    
        # Kaki kiri
        ctx.set_source_rgb(0.3, 0.8, 0.3)
        ctx.arc(-14, 61, 7, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(-20, 65 + leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.9, 0.2, 0.3)
        ctx.rectangle(-22, 88 + leg_offset, 16, 12)
        ctx.fill()
        
        # Kaki kanan
        ctx.set_source_rgb(0.3, 0.8, 0.3)
        ctx.arc(14, 61, 7, 0, 2*math.pi)
        ctx.fill()
        
        ctx.set_source_rgb(1, 0.85, 0.2)
        ctx.rectangle(8, 65 - leg_offset, 12, 30)
        ctx.fill()
        
        ctx.set_source_rgb(0.9, 0.2, 0.3)
        ctx.rectangle(6, 88 - leg_offset, 16, 12)
        ctx.fill()
    
    ctx.restore()

def create_player_asset():
    """Buat sprite sheet dengan 10 frame horizontal"""
    FRAME_WIDTH = 150
    FRAME_HEIGHT = 200
    
    # 8 frame movement + 2 frame idle
    directions = ["front", "back", "left", "right"]
    frames_per_direction = 2
    
    TOTAL_FRAMES = 10  # 8 movement + 2 idle
    
    sheet_width = FRAME_WIDTH * TOTAL_FRAMES
    sheet_height = FRAME_HEIGHT
    
    # Buat surface untuk sprite sheet
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, sheet_width, sheet_height)
    ctx = cairo.Context(surface)
    
    # Background transparan
    ctx.set_source_rgba(0, 0, 0, 0)
    ctx.paint()
    
    # ===== GAMBAR 8 FRAME MOVEMENT (frame 0-7) =====
    frame_index = 0
    for direction in directions:
        for frame in range(frames_per_direction):
            x_offset = frame_index * FRAME_WIDTH
            
            ctx.save()
            ctx.translate(x_offset, 0)
            draw_robot(ctx, FRAME_WIDTH//2, FRAME_HEIGHT//2 + 10, 
                      direction=direction, frame=frame, scale=0.7)
            ctx.restore()
            
            print(f"Frame {frame_index + 1}/10: {direction}_f{frame}")
            frame_index += 1
    
    x_offset = 8 * FRAME_WIDTH
    ctx.save()
    ctx.translate(x_offset, 0)
    draw_robot(ctx, FRAME_WIDTH//2, FRAME_HEIGHT//2 + 10, 
              direction="idle", frame=0, scale=0.7, idle_bounce=-3) 
    ctx.restore()
    print(f"Frame 9/10: idle_up")
    
    x_offset = 9 * FRAME_WIDTH
    ctx.save()
    ctx.translate(x_offset, 0)
    draw_robot(ctx, FRAME_WIDTH//2, FRAME_HEIGHT//2 + 10, 
              direction="idle", frame=0, scale=0.7, idle_bounce=3) 
    ctx.restore()
    print(f"Frame 10/10: idle_down")
    
    output_path = os.path.join(ASSETS_PATH, "player.png")
    surface.write_to_png(output_path)
    print(f"\n prite sheet berhasil dibuat: {output_path}")

if __name__ == "__main__":
    create_player_asset()