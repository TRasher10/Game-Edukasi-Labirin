import pygame
import os
import cairo
import math

ASSETS_PATH = "D:\\COLLEGE LIFE\\SEMESTER 3\\GRAFIKA KOMPUTER\\PROJECT\\Game-Edukasi-Labirin\\assets"

class Door:
    def __init__(self, grid_x, grid_y, tile_size):
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.x = grid_x * tile_size
        self.y = grid_y * tile_size
        self.tile_size = tile_size
        self.is_open = False
        self.show_prompt = False  

        closed_path = os.path.join(ASSETS_PATH, "door_closed.png")
        open_path = os.path.join(ASSETS_PATH, "door_open.png")

        self.closed = self.load_and_scale(closed_path, tile_size, tile_size)
        self.opened = self.load_and_scale(open_path, tile_size, tile_size)
        
        # Font untuk bubble chat
        self.font = pygame.font.Font(None, 28)

    def load_and_scale(self, path, w, h):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Gambar pintu tidak ditemukan: {path}")
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(img, (w, h))

    def check_collision(self, player):
        """Collision detection ketat untuk blocking fisik"""
        return (self.x < player.x + player.target_width and
                self.x + self.tile_size > player.x and
                self.y < player.y + player.target_height and
                self.y + self.tile_size > player.y)
    
    def check_proximity(self, player):
        """
        Deteksi proximity untuk bubble prompt (jarak lebih jauh dari collision)
        
        Args:
            player: Objek Player
            
        Returns:
            True jika player cukup dekat untuk memunculkan bubble
        """
        # Tambahkan padding untuk deteksi lebih jauh
        proximity_padding = 80  # Pixel tambahan untuk deteksi
        
        # Hitung pusat player
        player_center_x = player.x + player.target_width // 2
        player_center_y = player.y + player.target_height // 2
        
        # Hitung pusat door
        door_center_x = self.x + self.tile_size // 2
        door_center_y = self.y + self.tile_size // 2
        
        # Hitung jarak
        distance = math.sqrt(
            (player_center_x - door_center_x) ** 2 + 
            (player_center_y - door_center_y) ** 2
        )
        
        # Bubble muncul jika jarak < threshold
        threshold = (self.tile_size + player.target_width) // 2 + proximity_padding
        return distance < threshold

    def draw_bubble_chat(self, screen, cam_x, cam_y):
        """Gambar bubble chat di atas pintu menggunakan Cairo"""
        # Ukuran bubble
        bubble_width = 300
        bubble_height = 80
        
        # Posisi bubble (di atas pintu)
        bubble_x = self.x - cam_x + (self.tile_size // 2) - (bubble_width // 2)
        bubble_y = self.y - cam_y - bubble_height - 20
        
        # Buat Cairo surface untuk bubble
        data = bytearray(bubble_width * (bubble_height + 30) * 4)
        surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, 
                                                   bubble_width, bubble_height + 30)
        ctx = cairo.Context(surf)
        
        # ===== GAMBAR BUBBLE DENGAN CAIRO =====
        radius = 15
        
        # Shadow bubble
        ctx.set_source_rgba(0, 0, 0, 0.3)
        self._draw_rounded_rect(ctx, 3, 3, bubble_width - 6, bubble_height - 6, radius)
        ctx.fill()
        
        # Bubble utama dengan gradient
        gradient = cairo.LinearGradient(0, 0, 0, bubble_height)
        gradient.add_color_stop_rgb(0, 1, 1, 1)
        gradient.add_color_stop_rgb(1, 0.95, 0.95, 1)
        ctx.set_source(gradient)
        self._draw_rounded_rect(ctx, 0, 0, bubble_width, bubble_height, radius)
        ctx.fill()
        
        # Outline bubble
        ctx.set_source_rgb(0.3, 0.3, 0.4)
        ctx.set_line_width(3)
        self._draw_rounded_rect(ctx, 0, 0, bubble_width, bubble_height, radius)
        ctx.stroke()
        
        # Tail bubble (segitiga kecil ke bawah)
        tail_x = bubble_width // 2
        tail_y = bubble_height
        ctx.set_source_rgb(1, 1, 1)
        ctx.move_to(tail_x - 15, tail_y)
        ctx.line_to(tail_x, tail_y + 20)
        ctx.line_to(tail_x + 15, tail_y)
        ctx.close_path()
        ctx.fill_preserve()
        ctx.set_source_rgb(0.3, 0.3, 0.4)
        ctx.set_line_width(3)
        ctx.stroke()
        
        # Blit bubble ke screen
        img = pygame.image.frombuffer(bytes(data), (bubble_width, bubble_height + 30), 'ARGB')
        screen.blit(img, (bubble_x, bubble_y))
        
        # Gambar text di dalam bubble
        text_lines = [
            "Jawab soal untuk",
            "membuka pintu!"
        ]
        
        for i, line in enumerate(text_lines):
            text_surf = self.font.render(line, True, (50, 50, 80))
            text_rect = text_surf.get_rect(center=(bubble_x + bubble_width // 2, 
                                                    bubble_y + 20 + i * 25))
            screen.blit(text_surf, text_rect)
        
        # Gambar hint "Tekan ENTER"
        hint_font = pygame.font.Font(None, 22)
        hint_surf = hint_font.render("(Tekan ENTER atau KLIK)", True, (100, 100, 120))
        hint_rect = hint_surf.get_rect(center=(bubble_x + bubble_width // 2, 
                                               bubble_y + bubble_height - 15))
        screen.blit(hint_surf, hint_rect)
    
    def _draw_rounded_rect(self, ctx, x, y, width, height, radius):
        """Helper untuk rounded rectangle dengan Cairo"""
        ctx.new_path()
        ctx.arc(x + radius, y + radius, radius, math.pi, 3 * math.pi / 2)
        ctx.arc(x + width - radius, y + radius, radius, 3 * math.pi / 2, 0)
        ctx.arc(x + width - radius, y + height - radius, radius, 0, math.pi / 2)
        ctx.arc(x + radius, y + height - radius, radius, math.pi / 2, math.pi)
        ctx.close_path()
    
    def get_bubble_rect(self, cam_x, cam_y):
        """Dapatkan rect bubble untuk deteksi klik"""
        bubble_width = 300
        bubble_height = 80
        bubble_x = self.x - cam_x + (self.tile_size // 2) - (bubble_width // 2)
        bubble_y = self.y - cam_y - bubble_height - 20
        return pygame.Rect(bubble_x, bubble_y, bubble_width, bubble_height)

    def draw(self, screen, cam_x, cam_y):
        sprite = self.opened if self.is_open else self.closed
        screen.blit(sprite, (self.x - cam_x, self.y - cam_y))
        
        # Gambar bubble chat jika show_prompt True
        if self.show_prompt and not self.is_open:
            self.draw_bubble_chat(screen, cam_x, cam_y)