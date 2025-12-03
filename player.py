import pygame
import os

ASSETS_PATH = r"D:\COLLEGE LIFE\SEMESTER 3\GRAFIKA KOMPUTER\PROJECT\Game-Edukasi-Labirin\assets"

class Player:
    def __init__(self, x, y, tile_size):
        self.x = x
        self.y = y
        self.target_width = 120
        self.target_height = 120
        self.speed = 8
        self.tile_size = tile_size
        
        sprite_sheet_path = os.path.join(ASSETS_PATH, "player.png")
        if not os.path.exists(sprite_sheet_path):
            raise FileNotFoundError(f"Sprite sheet tidak ditemukan: {sprite_sheet_path}")
        
        self.sprite_sheet = pygame.image.load(sprite_sheet_path).convert_alpha()
        
        sheet_width = self.sprite_sheet.get_width()
        sheet_height = self.sprite_sheet.get_height()
        self.frame_width = sheet_width // 10  
        self.frame_height = sheet_height
        
        self.frames = []
        for i in range(10):
            frame = self.sprite_sheet.subsurface(
                pygame.Rect(i * self.frame_width, 0, self.frame_width, self.frame_height)
            )
            scaled_frame = pygame.transform.smoothscale(frame, (self.target_width, self.target_height))
            self.frames.append(scaled_frame)
        
        self.current_frame = 0  
        self.animation_speed = 0.15 
        self.animation_counter = 0
        
        self.sprite = self.frames[8]  
        
        self.is_moving = False
        self.direction = 'idle' 

    def update_animation(self):
        walk_speed = self.animation_speed  
        idle_speed = 0.05
        
        if not self.is_moving:
            self.animation_counter += idle_speed
            if self.animation_counter >= 1:
                self.animation_counter = 0
                if self.current_frame == 8:
                    self.current_frame = 9
                else:
                    self.current_frame = 8
        else:
            self.animation_counter += walk_speed
            
            if self.direction == 'down':
                base_frame = 0
                if self.animation_counter >= 1:
                    self.animation_counter = 0
                    if self.current_frame == base_frame:
                        self.current_frame = base_frame + 1
                    else:
                        self.current_frame = base_frame
            
            elif self.direction == 'up':
                base_frame = 2
                if self.animation_counter >= 1:
                    self.animation_counter = 0
                    if self.current_frame == base_frame:
                        self.current_frame = base_frame + 1
                    else:
                        self.current_frame = base_frame
            
            elif self.direction == 'right':
                base_frame = 4
                if self.animation_counter >= 1:
                    self.animation_counter = 0
                    if self.current_frame == base_frame:
                        self.current_frame = base_frame + 1
                    else:
                        self.current_frame = base_frame
            
            elif self.direction == 'left':
                base_frame = 6
                if self.animation_counter >= 1:
                    self.animation_counter = 0
                    if self.current_frame == base_frame:
                        self.current_frame = base_frame + 1
                    else:
                        self.current_frame = base_frame
        
        self.sprite = self.frames[self.current_frame]

    def move(self, dx, dy, maze, doors):
        if dx == 0 and dy == 0:
            self.is_moving = False
            self.direction = 'idle'
        else:
            self.is_moving = True
            
            if dx < 0:
                self.direction = 'left'
            elif dx > 0:
                self.direction = 'right'
            elif dy < 0:
                self.direction = 'up'
            elif dy > 0:
                self.direction = 'down'
        
        if dx != 0 or dy != 0:
            nx = self.x + dx * self.speed
            ny = self.y + dy * self.speed
            
            if self.check_collision(nx, ny, maze):
                self.is_moving = False
                return
            
            if self.check_door_collision(nx, ny, doors):
                self.is_moving = False
                return
            
            self.x, self.y = nx, ny
        
        self.update_animation()

    def check_collision(self, x, y, maze):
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
        player_rect = pygame.Rect(x, y, self.target_width, self.target_height)
        
        for door in doors:
            if not door.is_open and door.show_prompt:
                door_rect = pygame.Rect(door.x, door.y, door.tile_size, door.tile_size)
                if player_rect.colliderect(door_rect):
                    return True
        
        return False

    def draw(self, screen, cam_x, cam_y):
        screen.blit(self.sprite, (self.x - cam_x, self.y - cam_y))