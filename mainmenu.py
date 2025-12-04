import pygame
import cairo
import math
from pygame.locals import *
from infopage import InfoPage
from audio_manager import get_audio_manager


pygame.init()
info = pygame.display.Info()
SW, SH = info.current_w, info.current_h
FPS = 60

class MenuGraphics:
    
    @staticmethod
    def draw_logo_O(surface, x, y, size, color, rotation=0):
        ctx = cairo.Context(surface)
        center_x = x + size/2
        center_y = y + size/2
        outer_radius = size/2
        inner_radius = size/3
        
        ctx.set_source_rgba(0, 0, 0, 0.4)
        for i in range(6):
            angle = (i * math.pi / 3) + rotation
            px = center_x + (outer_radius + 3) * math.cos(angle) + 5
            py = center_y + (outer_radius + 3) * math.sin(angle) + 5
            if i == 0:
                ctx.move_to(px, py)
            else:
                ctx.line_to(px, py)
        ctx.close_path()
        ctx.fill()
        
        gradient = cairo.RadialGradient(center_x - size/4, center_y - size/4, 10,
                                       center_x, center_y, outer_radius)
        gradient.add_color_stop_rgba(0, 1, 1, 1, 0.9)
        gradient.add_color_stop_rgba(0.3, color[0]/255, color[1]/255, color[2]/255, 1)
        gradient.add_color_stop_rgba(0.7, color[0]/255*0.6, color[1]/255*0.6, color[2]/255*0.6, 1)
        gradient.add_color_stop_rgba(1, color[0]/255*0.3, color[1]/255*0.3, color[2]/255*0.3, 1)
        
        ctx.set_source(gradient)
        for i in range(6):
            angle = (i * math.pi / 3) + rotation
            px = center_x + outer_radius * math.cos(angle)
            py = center_y + outer_radius * math.sin(angle)
            if i == 0:
                ctx.move_to(px, py)
            else:
                ctx.line_to(px, py)
        ctx.close_path()
        ctx.fill_preserve()
        ctx.set_source_rgb(0, 0, 0)
        ctx.set_line_width(4)
        ctx.stroke()
        
        ctx.set_source_rgba(0.2, 0.2, 0.3, 0.3)
        ctx.arc(center_x, center_y, inner_radius, 0, 2 * math.pi)
        ctx.fill_preserve()
        ctx.set_source_rgb(0, 0, 0)
        ctx.set_line_width(3)
        ctx.stroke()
    
    @staticmethod
    def draw_logo_M_maze(surface, x, y, width, height, color):
        ctx = cairo.Context(surface)
        
        ctx.set_source_rgba(0, 0, 0, 0.4)
        ctx.move_to(x + 5, y + height + 5)
        ctx.line_to(x + 5, y + 5)
        ctx.line_to(x + width*0.25 + 5, y + height*0.4 + 5)
        ctx.line_to(x + width*0.5 + 5, y + 5)
        ctx.line_to(x + width*0.75 + 5, y + height*0.4 + 5)
        ctx.line_to(x + width + 5, y + 5)
        ctx.line_to(x + width + 5, y + height + 5)
        ctx.line_to(x + width*0.75 + 5, y + height + 5)
        ctx.line_to(x + width*0.75 + 5, y + height*0.5 + 5)
        ctx.line_to(x + width*0.5 + 5, y + height*0.3 + 5)
        ctx.line_to(x + width*0.25 + 5, y + height*0.5 + 5)
        ctx.line_to(x + width*0.25 + 5, y + height + 5)
        ctx.close_path()
        ctx.fill()
        
        gradient = cairo.LinearGradient(x, y, x, y + height)
        gradient.add_color_stop_rgb(0, color[0]/255, color[1]/255, color[2]/255)
        gradient.add_color_stop_rgb(0.5, color[0]/255*0.8, color[1]/255*0.8, color[2]/255*0.8)
        gradient.add_color_stop_rgb(1, color[0]/255*0.6, color[1]/255*0.6, color[2]/255*0.6)
        
        ctx.set_source(gradient)
        ctx.move_to(x, y + height)
        ctx.line_to(x, y)
        ctx.line_to(x + width*0.25, y + height*0.4)
        ctx.line_to(x + width*0.5, y)
        ctx.line_to(x + width*0.75, y + height*0.4)
        ctx.line_to(x + width, y)
        ctx.line_to(x + width, y + height)
        ctx.line_to(x + width*0.75, y + height)
        ctx.line_to(x + width*0.75, y + height*0.5)
        ctx.line_to(x + width*0.5, y + height*0.3)
        ctx.line_to(x + width*0.25, y + height*0.5)
        ctx.line_to(x + width*0.25, y + height)
        ctx.close_path()
        ctx.fill()
        
        ctx.save()
        ctx.move_to(x, y + height)
        ctx.line_to(x, y)
        ctx.line_to(x + width*0.25, y + height*0.4)
        ctx.line_to(x + width*0.5, y)
        ctx.line_to(x + width*0.75, y + height*0.4)
        ctx.line_to(x + width, y)
        ctx.line_to(x + width, y + height)
        ctx.line_to(x + width*0.75, y + height)
        ctx.line_to(x + width*0.75, y + height*0.5)
        ctx.line_to(x + width*0.5, y + height*0.3)
        ctx.line_to(x + width*0.25, y + height*0.5)
        ctx.line_to(x + width*0.25, y + height)
        ctx.close_path()
        ctx.clip()
        
        ctx.set_source_rgba(0, 0, 0, 0.3)
        ctx.set_line_width(3)
        cell_size = 15
        for i in range(0, int(width), cell_size):
            for j in range(0, int(height), cell_size):
                if (i + j) % 30 == 0:
                    ctx.move_to(x + i, y + j)
                    ctx.line_to(x + i + cell_size, y + j)
                    ctx.line_to(x + i + cell_size, y + j + cell_size)
                    ctx.stroke()
                elif (i - j) % 30 == 0:
                    ctx.move_to(x + i, y + j)
                    ctx.line_to(x + i, y + j + cell_size)
                    ctx.line_to(x + i + cell_size, y + j + cell_size)
                    ctx.stroke()
        
        ctx.restore()
        
        ctx.set_source_rgb(0, 0, 0)
        ctx.set_line_width(5)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(x, y + height)
        ctx.line_to(x, y)
        ctx.line_to(x + width*0.25, y + height*0.4)
        ctx.line_to(x + width*0.5, y)
        ctx.line_to(x + width*0.75, y + height*0.4)
        ctx.line_to(x + width, y)
        ctx.line_to(x + width, y + height)
        ctx.line_to(x + width*0.75, y + height)
        ctx.line_to(x + width*0.75, y + height*0.5)
        ctx.line_to(x + width*0.5, y + height*0.3)
        ctx.line_to(x + width*0.25, y + height*0.5)
        ctx.line_to(x + width*0.25, y + height)
        ctx.close_path()
        ctx.stroke()
    
    @staticmethod
    def draw_floating_shape(surface, x, y, size, shape_type, color, rotation):
        ctx = cairo.Context(surface)
        ctx.save()
        
        ctx.translate(x + size/2, y + size/2)
        ctx.rotate(rotation)
        ctx.translate(-(x + size/2), -(y + size/2))
        
        gradient = cairo.RadialGradient(x + size/3, y + size/3, size/4,
                                       x + size/2, y + size/2, size/2)
        gradient.add_color_stop_rgba(0, 1, 1, 1, 0.6)
        gradient.add_color_stop_rgba(0.5, color[0]/255, color[1]/255, color[2]/255, 0.5)
        gradient.add_color_stop_rgba(1, color[0]/255*0.5, color[1]/255*0.5, color[2]/255*0.5, 0.3)
        
        ctx.set_source(gradient)
        
        if shape_type == 'triangle':
            ctx.move_to(x + size/2, y)
            ctx.line_to(x, y + size)
            ctx.line_to(x + size, y + size)
            ctx.close_path()
        elif shape_type == 'square':
            ctx.rectangle(x, y, size, size)
        elif shape_type == 'circle':
            ctx.arc(x + size/2, y + size/2, size/2, 0, 2 * math.pi)
        elif shape_type == 'pentagon':
            for i in range(5):
                angle = (i * 2 * math.pi / 5) - math.pi/2
                px = x + size/2 + (size/2) * math.cos(angle)
                py = y + size/2 + (size/2) * math.sin(angle)
                if i == 0:
                    ctx.move_to(px, py)
                else:
                    ctx.line_to(px, py)
            ctx.close_path()
        
        ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.4)
        ctx.set_line_width(2)
        ctx.stroke()
        
        ctx.restore()
    
    @staticmethod
    def draw_button(surface, x, y, width, height, text, color, is_hovered=False):
        ctx = cairo.Context(surface)
        radius = 20
        
        ctx.set_source_rgba(0, 0, 0, 0.5)
        MenuGraphics._rounded_rect(ctx, x + 4, y + 4, width, height, radius)
        ctx.fill()
        
        if is_hovered:
            gradient = cairo.LinearGradient(x, y, x, y + height)
            gradient.add_color_stop_rgb(0, color[0]/255*1.2, color[1]/255*1.2, color[2]/255*1.2)
            gradient.add_color_stop_rgb(1, color[0]/255, color[1]/255, color[2]/255)
        else:
            gradient = cairo.LinearGradient(x, y, x, y + height)
            gradient.add_color_stop_rgb(0, color[0]/255, color[1]/255, color[2]/255)
            gradient.add_color_stop_rgb(1, color[0]/255*0.8, color[1]/255*0.8, color[2]/255*0.8)
        
        ctx.set_source(gradient)
        MenuGraphics._rounded_rect(ctx, x, y, width, height, radius)
        ctx.fill()
        
        ctx.set_source_rgba(1, 1, 1, 0.3 if not is_hovered else 0.6)
        ctx.set_line_width(3)
        MenuGraphics._rounded_rect(ctx, x, y, width, height, radius)
        ctx.stroke()
    
    @staticmethod
    def _rounded_rect(ctx, x, y, width, height, radius):
        ctx.new_path()
        ctx.arc(x + radius, y + radius, radius, math.pi, 3 * math.pi / 2)
        ctx.arc(x + width - radius, y + radius, radius, 3 * math.pi / 2, 0)
        ctx.arc(x + width - radius, y + height - radius, radius, 0, math.pi / 2)
        ctx.arc(x + radius, y + height - radius, radius, math.pi / 2, math.pi)
        ctx.close_path()


class MainMenu:
    def __init__(self):
        self.audio = get_audio_manager()
        self.audio.play_music('menu')
        self.screen = pygame.display.set_mode((SW, SH), FULLSCREEN)
        pygame.display.set_caption("GeoMaze - Main Menu")
        self.clock = pygame.time.Clock()
        
        self.logo_scale = 1.0
        
        self.font_title = pygame.font.Font(None, int(240 * self.logo_scale))
        self.font_button = pygame.font.Font(None, 50)
        
        self.button_surfaces = {}
        
        btn_width = 400
        btn_height = 70
        btn_x = SW // 2 - btn_width // 2
        start_y = SH // 2 + 50
        spacing = 85
        
        self.buttons = {
            'start': pygame.Rect(btn_x, start_y, btn_width, btn_height),
            'about': pygame.Rect(btn_x, start_y + spacing, btn_width, btn_height),
            'team': pygame.Rect(btn_x, start_y + spacing*2, btn_width, btn_height),
            'quit': pygame.Rect(btn_x, start_y + spacing*3, btn_width, btn_height)
        }
        
        self.hovered = None
        self.running = True
        
        self.shapes = [
            {'type': 'triangle', 'x': 100, 'y': 150, 'size': 60, 'rotation': 0, 'speed': 0.02},
            {'type': 'square', 'x': SW - 200, 'y': 200, 'size': 70, 'rotation': 0, 'speed': -0.015},
            {'type': 'circle', 'x': 150, 'y': SH - 200, 'size': 80, 'rotation': 0, 'speed': 0.01},
            {'type': 'pentagon', 'x': SW - 180, 'y': SH - 250, 'size': 65, 'rotation': 0, 'speed': -0.025},
            {'type': 'triangle', 'x': SW // 2 - 400, 'y': 100, 'size': 50, 'rotation': 0, 'speed': 0.018},
            {'type': 'square', 'x': SW // 2 + 400, 'y': 120, 'size': 55, 'rotation': 0, 'speed': -0.022},
        ]
        
        self.o_rotation = 0
    
    def draw_background(self):
        for i in range(SH):
            ratio = i / SH
            r = int(30 + (50 - 30) * ratio)
            g = int(30 + (70 - 30) * ratio)
            b = int(80 + (120 - 80) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, i), (SW, i))
    
    def draw_logo(self):
        offset_x = 0
        offset_y = 0
        
        ge_width = int(260 * self.logo_scale)
        o_width = int(240 * self.logo_scale)
        maze_width = int(450 * self.logo_scale)
        total_width = ge_width + o_width + maze_width
        
        start_x = (SW // 2 - total_width // 2) + offset_x
        logo_y = (SH // 2 - 350) + offset_y
        
        data = bytearray(SW * 400 * 4)
        surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, SW, 400)
        
        text_surf = self.font_title.render("Ge", True, (255, 255, 255))
        
        ge_offset_x = 10
        ge_offset_y = 35
        
        text_x = start_x + ge_offset_x
        
        o_x = start_x + ge_width
        MenuGraphics.draw_logo_O(surf, o_x, 0, int(240 * self.logo_scale), (70, 180, 255), self.o_rotation)
        
        maze_x = o_x + o_width
        text_surf_maze = self.font_title.render("Maze", True, (255, 255, 255))
        
        maze_offset_x = 10
        maze_offset_y = 35
        
        img = pygame.image.frombuffer(bytes(data), (SW, 400), 'ARGB')
        self.screen.blit(img, (0, logo_y))
        self.screen.blit(text_surf, (text_x, logo_y + 5 + ge_offset_y))
        self.screen.blit(text_surf_maze, (maze_x + maze_offset_x, logo_y + 5 + maze_offset_y))
        
        subtitle = self.font_button.render("A Geometric Maze Adventure", True, (200, 220, 255))
        self.screen.blit(subtitle, subtitle.get_rect(center=(SW // 2, logo_y + 280)))
    
    def draw_floating_shapes(self):
        data = bytearray(SW * SH * 4)
        surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, SW, SH)
        
        for shape in self.shapes:
            color = (100, 200, 255)
            MenuGraphics.draw_floating_shape(surf, shape['x'], shape['y'], shape['size'],
                                           shape['type'], color, shape['rotation'])
            shape['rotation'] += shape['speed']
        
        img = pygame.image.frombuffer(bytes(data), (SW, SH), 'ARGB')
        self.screen.blit(img, (0, 0))
    
    def draw_buttons(self):
        button_texts = {
            'start': 'START',
            'about': 'About',
            'team': 'My Team',
            'quit': 'Quit'
        }
        
        for key, rect in self.buttons.items():
            is_hovered = (self.hovered == key)
            cache_key = f"{key}_{'hover' if is_hovered else 'normal'}"
            
            if cache_key not in self.button_surfaces:
                data = bytearray(rect.width * rect.height * 4)
                surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, 
                                                         rect.width, rect.height)
                
                color = (70, 150, 230) if key == 'start' else (90, 120, 180)
                MenuGraphics.draw_button(surf, 0, 0, rect.width, rect.height,
                                       button_texts[key], color, is_hovered)
                
                self.button_surfaces[cache_key] = pygame.image.frombuffer(
                    bytes(data), (rect.width, rect.height), 'ARGB')
            
            self.screen.blit(self.button_surfaces[cache_key], (rect.x, rect.y))
            
            text = self.font_button.render(button_texts[key], True, (255, 255, 255))
            self.screen.blit(text, text.get_rect(center=rect.center))
    
    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        old_hovered = self.hovered
        self.hovered = None
        
        for key, rect in self.buttons.items():
            if rect.collidepoint(mouse_pos):
                self.hovered = key
        
        if old_hovered != self.hovered:
            if old_hovered:
                cache_key_old = f"{old_hovered}_hover"
                if cache_key_old in self.button_surfaces:
                    del self.button_surfaces[cache_key_old]
            if self.hovered:
                cache_key_new = f"{self.hovered}_normal"
                if cache_key_new in self.button_surfaces:
                    del self.button_surfaces[cache_key_new]
        
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                self.running = False
                return 'quit'
            
            if event.type == MOUSEBUTTONDOWN:
                if self.hovered:
                    self.audio.play_sound('click')
                    if self.hovered == 'start':
                        self.audio.stop_music()
                        return 'start'
                    elif self.hovered == 'quit':
                        self.running = False
                        return 'quit'
                    elif self.hovered == 'about':
                        return 'about'
                    elif self.hovered == 'team':
                        return 'team'
        
        return None
    
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            
            action = self.handle_events()
            
            if action == 'start':
                print("Starting game...")
                self.running = False
                return 'start'
                
            elif action == 'quit':
                self.running = False
                return 'quit'
                
            elif action == 'about':
                info = InfoPage('about')
                if info.run() == 'quit':
                    return 'quit'
                    
            elif action == 'team':
                info = InfoPage('team')
                if info.run() == 'quit':
                    return 'quit'
            
            self.draw_background()
            self.draw_floating_shapes()
            self.draw_logo()
            self.draw_buttons()
            
            self.o_rotation += 0.01
            pygame.display.flip()
        
        pygame.quit()
        return 'quit'


if __name__ == "__main__":
    menu = MainMenu()
    result = menu.run()
    
    if result == 'start':
        print("Game will start here!")