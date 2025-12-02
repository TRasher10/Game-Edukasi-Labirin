import pygame
import cairo
import math
from pygame.locals import *

pygame.init()
info = pygame.display.Info()
SW, SH = info.current_w, info.current_h
FPS = 60

class LevelGraphics:
    
    @staticmethod
    def draw_heart(surface, x, y, size, color, is_empty=False):
        """Gambar hati menggunakan Cairo"""
        ctx = cairo.Context(surface)
        
        # Shadow
        if not is_empty:
            ctx.set_source_rgba(0, 0, 0, 0.4)
            LevelGraphics._heart_path(ctx, x + 3, y + 3, size)
            ctx.fill()
        
        # Heart utama
        if is_empty:
            # Hati kosong (outline saja)
            ctx.set_source_rgba(0.3, 0.3, 0.3, 0.5)
        else:
            # Hati penuh dengan gradient
            gradient = cairo.RadialGradient(x + size*0.3, y + size*0.3, size*0.2,
                                           x + size*0.5, y + size*0.5, size*0.7)
            gradient.add_color_stop_rgba(0, 1, 0.7, 0.7, 1)
            gradient.add_color_stop_rgba(0.5, color[0]/255, color[1]/255, color[2]/255, 1)
            gradient.add_color_stop_rgba(1, color[0]/255*0.6, color[1]/255*0.6, color[2]/255*0.6, 1)
            ctx.set_source(gradient)
        
        LevelGraphics._heart_path(ctx, x, y, size)
        ctx.fill_preserve()
        
        # Outline
        ctx.set_source_rgb(0.2, 0, 0)
        ctx.set_line_width(3)
        ctx.stroke()
    
    @staticmethod
    def _heart_path(ctx, x, y, size):
        """Path untuk bentuk hati"""
        ctx.new_path()
        
        # Titik bawah hati
        ctx.move_to(x + size/2, y + size)
        
        # Sisi kanan bawah ke kanan atas
        ctx.curve_to(
            x + size/2, y + size*0.7,
            x + size, y + size*0.7,
            x + size, y + size*0.35
        )
        
        # Lengkungan kanan atas
        ctx.arc(x + size*0.75, y + size*0.25, size*0.25, 0, math.pi)
        
        # Lengkungan kiri atas
        ctx.arc(x + size*0.25, y + size*0.25, size*0.25, 0, math.pi)
        
        # Sisi kiri atas ke kiri bawah
        ctx.curve_to(
            x, y + size*0.7,
            x + size/2, y + size*0.7,
            x + size/2, y + size
        )
    
    @staticmethod
    def draw_difficulty_button(surface, x, y, width, height, title, description, 
                               color, icon_type, is_hovered=False):
        """Gambar button pemilihan difficulty yang lebih menarik"""
        ctx = cairo.Context(surface)
        radius = 25
        
        # Shadow
        ctx.set_source_rgba(0, 0, 0, 0.5)
        LevelGraphics._rounded_rect(ctx, x + 5, y + 5, width, height, radius)
        ctx.fill()
        
        # Background dengan gradient
        if is_hovered:
            gradient = cairo.LinearGradient(x, y, x, y + height)
            gradient.add_color_stop_rgb(0, color[0]/255*1.3, color[1]/255*1.3, color[2]/255*1.3)
            gradient.add_color_stop_rgb(0.5, color[0]/255*1.1, color[1]/255*1.1, color[2]/255*1.1)
            gradient.add_color_stop_rgb(1, color[0]/255, color[1]/255, color[2]/255)
        else:
            gradient = cairo.LinearGradient(x, y, x, y + height)
            gradient.add_color_stop_rgb(0, color[0]/255, color[1]/255, color[2]/255)
            gradient.add_color_stop_rgb(1, color[0]/255*0.7, color[1]/255*0.7, color[2]/255*0.7)
        
        ctx.set_source(gradient)
        LevelGraphics._rounded_rect(ctx, x, y, width, height, radius)
        ctx.fill()
        
        # Border dengan glow effect jika hover
        if is_hovered:
            ctx.set_source_rgba(1, 1, 1, 0.7)
            ctx.set_line_width(4)
        else:
            ctx.set_source_rgba(1, 1, 1, 0.4)
            ctx.set_line_width(3)
        LevelGraphics._rounded_rect(ctx, x, y, width, height, radius)
        ctx.stroke()
        
        # Icon area di atas
        icon_size = 100
        icon_x = x + width/2 - icon_size/2
        icon_y = y + 40
        
        if icon_type == 'beginner':
            # Icon untuk pemula (bintang)
            LevelGraphics._draw_star(ctx, icon_x + icon_size/2, icon_y + icon_size/2, 
                                    icon_size/2, (255, 220, 100))
        elif icon_type == 'expert':
            # Icon untuk sepuh (3 hati)
            heart_size = 28
            spacing = 35
            start_x = icon_x + icon_size/2 - spacing
            LevelGraphics.draw_heart(surface, start_x, icon_y + 35, heart_size, (220, 50, 70))
            LevelGraphics.draw_heart(surface, start_x + spacing, icon_y + 35, heart_size, (220, 50, 70))
            LevelGraphics.draw_heart(surface, start_x + spacing*2, icon_y + 35, heart_size, (220, 50, 70))
    
    @staticmethod
    def _draw_star(ctx, cx, cy, radius, color):
        """Gambar bintang 5 untuk icon pemula"""
        ctx.set_source_rgba(0, 0, 0, 0.3)
        points = 5
        for i in range(points * 2):
            angle = (i * math.pi / points) - math.pi/2
            r = radius if i % 2 == 0 else radius * 0.4
            x = cx + r * math.cos(angle) + 3
            y = cy + r * math.sin(angle) + 3
            if i == 0:
                ctx.move_to(x, y)
            else:
                ctx.line_to(x, y)
        ctx.close_path()
        ctx.fill()
        
        # Bintang dengan gradient
        gradient = cairo.RadialGradient(cx - radius*0.3, cy - radius*0.3, radius*0.2,
                                       cx, cy, radius)
        gradient.add_color_stop_rgb(0, 1, 1, 0.8)
        gradient.add_color_stop_rgb(0.5, color[0]/255, color[1]/255, color[2]/255)
        gradient.add_color_stop_rgb(1, color[0]/255*0.6, color[1]/255*0.6, color[2]/255*0.6)
        ctx.set_source(gradient)
        
        for i in range(points * 2):
            angle = (i * math.pi / points) - math.pi/2
            r = radius if i % 2 == 0 else radius * 0.4
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            if i == 0:
                ctx.move_to(x, y)
            else:
                ctx.line_to(x, y)
        ctx.close_path()
        ctx.fill_preserve()
        
        ctx.set_source_rgb(0.4, 0.3, 0)
        ctx.set_line_width(3)
        ctx.stroke()
    
    @staticmethod
    def _rounded_rect(ctx, x, y, width, height, radius):
        ctx.new_path()
        ctx.arc(x + radius, y + radius, radius, math.pi, 3 * math.pi / 2)
        ctx.arc(x + width - radius, y + radius, radius, 3 * math.pi / 2, 0)
        ctx.arc(x + width - radius, y + height - radius, radius, 0, math.pi / 2)
        ctx.arc(x + radius, y + height - radius, radius, math.pi / 2, math.pi)
        ctx.close_path()


class LevelMenu:
    def __init__(self):
        self.screen = pygame.display.set_mode((SW, SH), FULLSCREEN)
        pygame.display.set_caption("GeoMaze - Pilih Level")
        self.clock = pygame.time.Clock()
        
        self.font_title = pygame.font.Font(None, 100)
        self.font_button = pygame.font.Font(None, 60)
        self.font_desc = pygame.font.Font(None, 36)
        
        self.button_surfaces = {}
        
        btn_width = 450
        btn_height = 350
        spacing = 100
        total_width = btn_width * 2 + spacing
        start_x = SW // 2 - total_width // 2
        btn_y = SH // 2 - 100
        
        self.buttons = {
            'beginner': pygame.Rect(start_x, btn_y, btn_width, btn_height),
            'expert': pygame.Rect(start_x + btn_width + spacing, btn_y, btn_width, btn_height)
        }
        
        self.hovered = None
        self.running = True
    
    def draw_background(self):
        """Background gradient"""
        for i in range(SH):
            ratio = i / SH
            r = int(25 + (45 - 25) * ratio)
            g = int(25 + (60 - 25) * ratio)
            b = int(70 + (100 - 70) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, i), (SW, i))
    
    def draw_title(self):
        """Judul halaman"""
        title = self.font_title.render("PILIH TINGKAT KESULITAN", True, (255, 255, 255))
        title_rect = title.get_rect(center=(SW // 2, 150))
        
        # Shadow
        shadow = self.font_title.render("PILIH TINGKAT KESULITAN", True, (0, 0, 0))
        self.screen.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
        
        self.screen.blit(title, title_rect)
    
    def draw_buttons(self):
        """Gambar kedua button level"""
        button_data = {
            'beginner': {
                'title': 'PEMULA',
                'desc': ['Mode santai dengan', 'penjelasan jawaban'],
                'color': (70, 180, 120),
                'icon': 'beginner'
            },
            'expert': {
                'title': 'SEPUH',
                'desc': ['Mode menantang', 'Tanpa Penjelasan'],
                'color': (200, 70, 70),
                'icon': 'expert'
            }
        }
        
        for key, rect in self.buttons.items():
            is_hovered = (self.hovered == key)
            cache_key = f"{key}_{'hover' if is_hovered else 'normal'}"
            data = button_data[key]
            
            # Selalu render ulang button (lebih aman untuk menghindari key error)
            buffer = bytearray(rect.width * rect.height * 4)
            surf = cairo.ImageSurface.create_for_data(buffer, cairo.FORMAT_ARGB32, 
                                                     rect.width, rect.height)
            
            LevelGraphics.draw_difficulty_button(surf, 0, 0, rect.width, rect.height,
                                                data['title'], data['desc'], 
                                                data['color'], data['icon'], is_hovered)
            
            img = pygame.image.frombuffer(bytes(buffer), (rect.width, rect.height), 'ARGB')
            self.screen.blit(img, (rect.x, rect.y))
            
            # Text title
            title = self.font_button.render(data['title'], True, (255, 255, 255))
            title_rect = title.get_rect(center=(rect.centerx, rect.y + 180))
            self.screen.blit(title, title_rect)
            
            # Description lines
            for i, line in enumerate(data['desc']):
                desc = self.font_desc.render(line, True, (230, 230, 230))
                desc_rect = desc.get_rect(center=(rect.centerx, rect.y + 240 + i * 35))
                self.screen.blit(desc, desc_rect)
    
    def draw_back_hint(self):
        """Hint untuk kembali"""
        hint = self.font_desc.render("Tekan ESC untuk kembali", True, (180, 180, 200))
        self.screen.blit(hint, hint.get_rect(center=(SW // 2, SH - 80)))
    
    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        self.hovered = None
        
        for key, rect in self.buttons.items():
            if rect.collidepoint(mouse_pos):
                self.hovered = key
        
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                self.running = False
                return 'back'
            
            if event.type == MOUSEBUTTONDOWN:
                if self.hovered == 'beginner':
                    return 'beginner'
                elif self.hovered == 'expert':
                    return 'expert'
        
        return None
    
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            
            action = self.handle_events()
            if action in ['beginner', 'expert']:
                self.running = False
                return action
            elif action == 'back':
                self.running = False
                return 'back'
            
            self.draw_background()
            self.draw_title()
            self.draw_buttons()
            self.draw_back_hint()
            
            pygame.display.flip()
        
        return 'back'


if __name__ == "__main__":
    menu = LevelMenu()
    result = menu.run()
    print(f"Selected: {result}")
    pygame.quit()