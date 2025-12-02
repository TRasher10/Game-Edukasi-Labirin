# # import pygame
# # import os

# # ASSETS_PATH = r"E:\Semester 3\Grafkom\Projek_Grafkom\assets"

# # class Player:
# #     def __init__(self, x, y, tile_size):
# #         self.x = x
# #         self.y = y
# #         self.target_width = 120
# #         self.target_height = 120
# #         self.speed = 8
# #         self.tile_size = tile_size

# #         sprite_path = os.path.join(ASSETS_PATH, "player.png")
# #         self.sprite = self.load_and_scale(sprite_path, self.target_width, self.target_height)

# #     def load_and_scale(self, path, w, h):
# #         if not os.path.exists(path):
# #             raise FileNotFoundError(f"Gambar tidak ditemukan: {path}")
# #         img = pygame.image.load(path).convert_alpha()
# #         return pygame.transform.smoothscale(img, (w, h))

# #     def move(self, dx, dy, maze):
# #         if dx == dy == 0:
# #             return
# #         nx = self.x + dx * self.speed
# #         ny = self.y + dy * self.speed
# #         if not self.check_collision(nx, ny, maze):
# #             self.x, self.y = nx, ny

# #     def check_collision(self, x, y, maze):
# #         margin = 10
# #         points = [
# #             (x + margin, y + margin),
# #             (x + self.target_width - margin, y + margin),
# #             (x + margin, y + self.target_height - margin),
# #             (x + self.target_width - margin, y + self.target_height - margin),
# #         ]
# #         for px, py in points:
# #             mx, my = int(px // self.tile_size), int(py // self.tile_size)
# #             if not (0 <= my < len(maze) and 0 <= mx < len(maze[0])) or maze[my][mx] == 1:
# #                 return True
# #         return False

# #     def draw(self, screen, cam_x, cam_y):
# #         screen.blit(self.sprite, (self.x - cam_x, self.y - cam_y))
# import pygame
# import os

# ASSETS_PATH = r"E:\Semester 3\Grafkom\Projek_Grafkom\assets"

# class Player:
#     def __init__(self, x, y, tile_size):
#         self.x = x
#         self.y = y
#         self.target_width = 120
#         self.target_height = 120
#         self.speed = 8
#         self.tile_size = tile_size

#         sprite_path = os.path.join(ASSETS_PATH, "player.png")
#         self.sprite = self.load_and_scale(sprite_path, self.target_width, self.target_height)

#     def load_and_scale(self, path, w, h):
#         if not os.path.exists(path):
#             raise FileNotFoundError(f"Gambar tidak ditemukan: {path}")
#         img = pygame.image.load(path).convert_alpha()
#         return pygame.transform.smoothscale(img, (w, h))

#     def move(self, dx, dy, maze, doors):
#         """
#         Gerakkan player dengan collision detection untuk maze dan pintu
        
#         Args:
#             dx: Pergerakan horizontal (-1, 0, 1)
#             dy: Pergerakan vertikal (-1, 0, 1)
#             maze: Array 2D maze
#             doors: List objek Door
#         """
#         if dx == dy == 0:
#             return
        
#         nx = self.x + dx * self.speed
#         ny = self.y + dy * self.speed
        
#         # Cek collision dengan maze walls
#         if self.check_collision(nx, ny, maze):
#             return
        
#         # Cek collision dengan pintu yang tertutup
#         if self.check_door_collision(nx, ny, doors):
#             return
        
#         # Jika tidak ada collision, gerakkan player
#         self.x, self.y = nx, ny

#     def check_collision(self, x, y, maze):
#         """Cek collision dengan dinding maze"""
#         margin = 10
#         points = [
#             (x + margin, y + margin),
#             (x + self.target_width - margin, y + margin),
#             (x + margin, y + self.target_height - margin),
#             (x + self.target_width - margin, y + self.target_height - margin),
#         ]
#         for px, py in points:
#             mx, my = int(px // self.tile_size), int(py // self.tile_size)
#             if not (0 <= my < len(maze) and 0 <= mx < len(maze[0])) or maze[my][mx] == 1:
#                 return True
#         return False
    
#     def check_door_collision(self, x, y, doors):
#         """
#         Cek collision dengan pintu yang tertutup
#         Pintu hanya terblokir jika bubble prompt sedang muncul (show_prompt = True)
        
#         Args:
#             x: Posisi x yang akan dicek
#             y: Posisi y yang akan dicek
#             doors: List objek Door
            
#         Returns:
#             True jika bertabrakan dengan pintu tertutup yang bubble-nya muncul, False jika tidak
#         """
#         # Buat rect untuk posisi player yang baru
#         player_rect = pygame.Rect(x, y, self.target_width, self.target_height)
        
#         for door in doors:
#             # Hanya cek pintu yang masih tertutup DAN bubble prompt sedang muncul
#             if not door.is_open and door.show_prompt:
#                 # Buat rect untuk pintu
#                 door_rect = pygame.Rect(door.x, door.y, door.tile_size, door.tile_size)
                
#                 # Cek apakah player bersentuhan dengan pintu
#                 if player_rect.colliderect(door_rect):
#                     return True
        
#         return False

#     def draw(self, screen, cam_x, cam_y):
#         screen.blit(self.sprite, (self.x - cam_x, self.y - cam_y))


import pygame
import os

ASSETS_PATH = "D:\\COLLEGE LIFE\\SEMESTER 3\\GRAFIKA KOMPUTER\\PROJECT\\Game-Edukasi-Labirin\\assets"

class Player:
    def __init__(self, x, y, tile_size):
        self.x = x
        self.y = y
        self.target_width = 120
        self.target_height = 120
        self.speed = 8
        self.tile_size = tile_size
        
        # Load semua sprite untuk animasi
        self.sprites = {
            'idle': self.load_and_scale(os.path.join(ASSETS_PATH, "player_idle.png"), 
                                       self.target_width, self.target_height),
            'left': self.load_and_scale(os.path.join(ASSETS_PATH, "player_left.png"), 
                                       self.target_width, self.target_height),
            'right': self.load_and_scale(os.path.join(ASSETS_PATH, "player_right.png"), 
                                        self.target_width, self.target_height),
            'up': self.load_and_scale(os.path.join(ASSETS_PATH, "player_up.png"), 
                                     self.target_width, self.target_height),
            'down': self.load_and_scale(os.path.join(ASSETS_PATH, "player_down.png"), 
                                       self.target_width, self.target_height)
        }
        
        # State animasi
        self.current_state = 'idle'  # idle, left, right, up, down
        self.sprite = self.sprites['idle']

    def load_and_scale(self, path, w, h):
        """Load dan scale sprite"""
        if not os.path.exists(path):
            # Jika file tidak ada, gunakan player.png default sebagai fallback
            fallback = os.path.join(ASSETS_PATH, "player.png")
            if os.path.exists(fallback):
                print(f"⚠ {os.path.basename(path)} tidak ditemukan, menggunakan player.png")
                path = fallback
            else:
                raise FileNotFoundError(f"Gambar tidak ditemukan: {path}")
        
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(img, (w, h))

    def move(self, dx, dy, maze, doors):
        """
        Gerakkan player dengan collision detection dan update animasi
        
        Args:
            dx: Pergerakan horizontal (-1, 0, 1)
            dy: Pergerakan vertikal (-1, 0, 1)
            maze: Array 2D maze
            doors: List objek Door
        """
        # Update state animasi berdasarkan input
        if dx == 0 and dy == 0:
            # Tidak ada input, kembali ke idle
            self.current_state = 'idle'
        else:
            # Ada input, tentukan arah prioritas
            if dx < 0:  # Kiri
                self.current_state = 'left'
            elif dx > 0:  # Kanan
                self.current_state = 'right'
            elif dy < 0:  # Atas
                self.current_state = 'up'
            elif dy > 0:  # Bawah
                self.current_state = 'down'
        
        # Update sprite sesuai state
        self.sprite = self.sprites[self.current_state]
        
        # Movement logic (seperti sebelumnya)
        if dx == dy == 0:
            return
        
        nx = self.x + dx * self.speed
        ny = self.y + dy * self.speed
        
        # Cek collision dengan maze walls
        if self.check_collision(nx, ny, maze):
            return
        
        # Cek collision dengan pintu yang tertutup
        if self.check_door_collision(nx, ny, doors):
            return
        
        # Jika tidak ada collision, gerakkan player
        self.x, self.y = nx, ny

    def check_collision(self, x, y, maze):
        """Cek collision dengan dinding maze"""
        margin = 10
        points = [
            (x + margin, y + margin),
            (x + self.target_width - margin, y + margin),
            (x + margin, y + self.target_height - margin),
            (x + self.target_width - margin, y + self.target_height - margin),
        ]
        for px, py in points:
            mx, my = int(px // self.tile_size), int(py // self.tile_size)
            if not (0 <= my < len(maze) and 0 <= mx < len(maze[0])) or maze[my][mx] == 1:
                return True
        return False
    
    def check_door_collision(self, x, y, doors):
        """
        Cek collision dengan pintu yang tertutup
        Pintu hanya terblokir jika bubble prompt sedang muncul (show_prompt = True)
        
        Args:
            x: Posisi x yang akan dicek
            y: Posisi y yang akan dicek
            doors: List objek Door
            
        Returns:
            True jika bertabrakan dengan pintu tertutup yang bubble-nya muncul, False jika tidak
        """
        # Buat rect untuk posisi player yang baru
        player_rect = pygame.Rect(x, y, self.target_width, self.target_height)
        
        for door in doors:
            # Hanya cek pintu yang masih tertutup DAN bubble prompt sedang muncul
            if not door.is_open and door.show_prompt:
                # Buat rect untuk pintu
                door_rect = pygame.Rect(door.x, door.y, door.tile_size, door.tile_size)
                
                # Cek apakah player bersentuhan dengan pintu
                if player_rect.colliderect(door_rect):
                    return True
        
        return False

    def draw(self, screen, cam_x, cam_y):
        """Gambar sprite player sesuai state animasi saat ini"""
        screen.blit(self.sprite, (self.x - cam_x, self.y - cam_y))