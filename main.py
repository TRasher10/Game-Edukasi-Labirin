import pygame
import os
import cairo
from pygame.locals import *
from shapedrawer import ShapeDrawer
from question import Question
from player import Player
from door import Door
from camera import Camera
from minimap import Minimap
from maze import maze
from mainmenu import MainMenu
from levelmenu import LevelMenu, LevelGraphics

ASSETS_PATH = "D:\\COLLEGE LIFE\\SEMESTER 3\\GRAFIKA KOMPUTER\\PROJECT\\Game-Edukasi-Labirin\\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)
pygame.init()
info = pygame.display.Info()
SW, SH = info.current_w, info.current_h
TILE_SIZE = 180  
FPS = 60

FLOOR_COLOR = (70, 70, 90)
WALL_COLOR = (20, 20, 40)
GRID_COLOR = (100, 100, 130)
SKY_COLOR = (50, 50, 70)
GOAL_COLOR = (0, 200, 100)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


if not os.path.exists(os.path.join(ASSETS_PATH, "player.png")):
    print("Membuat karakter...")
    import playerdrawer
    playerdrawer.create_player_asset()

if not os.path.exists(os.path.join(ASSETS_PATH, "door_closed.png")):
    print("Membuat pintu...")
    import doordrawer
    doordrawer.create_door_closed()
    doordrawer.create_door_open()
    
if not os.path.exists(os.path.join(ASSETS_PATH, "floor.png")):
    print("Membuat texture lantai, tembok, dan goal...")
    import texturedrawer
    texturedrawer.create_floor()
    texturedrawer.create_wall()
    texturedrawer.create_goal()

class Game:
    def __init__(self, difficulty='beginner'):
        self.screen = pygame.display.set_mode((SW, SH), FULLSCREEN)
        pygame.display.set_caption("LABIRIN BANGUN DATAR")
        self.clock = pygame.time.Clock()
        
        self.difficulty = difficulty  # 'beginner' atau 'expert'

        self.floor_img = pygame.image.load(os.path.join(ASSETS_PATH, "floor.png")).convert_alpha()
        self.wall_img = pygame.image.load(os.path.join(ASSETS_PATH, "wall.png")).convert_alpha()
        self.goal_img = pygame.image.load(os.path.join(ASSETS_PATH, "goal.png")).convert_alpha()

        self.floor_img = pygame.transform.smoothscale(self.floor_img, (TILE_SIZE, TILE_SIZE))
        self.wall_img = pygame.transform.smoothscale(self.wall_img, (TILE_SIZE, TILE_SIZE))
        self.goal_img = pygame.transform.smoothscale(self.goal_img, (TILE_SIZE, TILE_SIZE))
        
        self.maze = maze
        self.player = Player(TILE_SIZE + 30, TILE_SIZE + 30, TILE_SIZE)
        self.doors = [Door(x, y, TILE_SIZE) for y, row in enumerate(maze) for x, cell in enumerate(row) if cell == 2]
        self.question = Question()
        self.camera = Camera(SW, SH, len(maze[0]), len(maze), TILE_SIZE)
        self.minimap = Minimap(maze, SW, SH, TILE_SIZE)

        self.font = pygame.font.Font(None, 50)
        self.small = pygame.font.Font(None, 36)
        
        # State management untuk popup soal
        self.show_q = False
        self.show_wrong = False
        self.show_exp = False
        self.show_correct = False
        
        self.current_door = None
        self.selected = None
        self.running = True
        self.won = False
        self.game_over = False  # Untuk mode expert
        self.opts = []
        
        # Buttons untuk state management
        self.btn_see_explanation = None
        self.btn_try_again = None
        self.btn_continue = None
        
        # State untuk bubble prompt
        self.door_with_prompt = None
        
        # Sistem nyawa untuk mode expert
        self.max_lives = 3
        self.current_lives = 3 if difficulty == 'expert' else 0

    def draw_lives(self):
        """Gambar sistem nyawa di kanan atas untuk mode expert"""
        if self.difficulty != 'expert':
            return
        
        heart_size = 50
        spacing = 60
        start_x = SW - 250
        start_y = 30
        
        # Background semi-transparan
        padding = 20
        bg_width = spacing * 3 + padding * 2
        bg_height = heart_size + padding * 2
        
        overlay = pygame.Surface((bg_width, bg_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (start_x - padding, start_y - padding))
        
        # Gambar hati
        for i in range(self.max_lives):
            data = bytearray(heart_size * heart_size * 4)
            surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, 
                                                     heart_size, heart_size)
            
            is_empty = i >= self.current_lives
            LevelGraphics.draw_heart(surf, 0, 0, heart_size, (220, 50, 70), is_empty)
            
            img = pygame.image.frombuffer(bytes(data), (heart_size, heart_size), 'ARGB')
            self.screen.blit(img, (start_x + i * spacing, start_y))

    def draw_maze(self):
        for y in range(len(self.maze)):
            for x in range(len(self.maze[y])):
                rx = x * TILE_SIZE - self.camera.x
                ry = y * TILE_SIZE - self.camera.y
                rect = pygame.Rect(rx, ry, TILE_SIZE, TILE_SIZE)
                if not (rect.right >= 0 and rect.left <= SW and rect.bottom >= 0 and rect.top <= SH):
                    continue

                cell = self.maze[y][x]
                if cell == 1:
                    self.screen.blit(self.wall_img, (rx, ry))
                elif cell == 3:
                    self.screen.blit(self.goal_img, (rx, ry))
                else:
                    self.screen.blit(self.floor_img, (rx, ry))

    def draw_shape(self, typ, x, y, sz):
        data = bytearray(sz * sz * 4)
        surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, sz, sz)
        col = (70, 130, 255)

        if typ == 'circle':
            ShapeDrawer.draw_circle(surf, 10, 10, (sz-20)//2, col)
        elif typ == 'triangle':
            ShapeDrawer.draw_triangle(surf, 10, 10, sz-20, col)
        elif typ == 'square':
            ShapeDrawer.draw_square(surf, 10, 10, sz-20, col)
        elif typ == 'rectangle':
            ShapeDrawer.draw_rectangle(surf, 10, 10, sz-20, sz//2 - 10, col)
        elif typ == 'trapezoid':
            ShapeDrawer.draw_trapezoid(surf, 10, 10, sz-20, col)
        elif typ == 'pentagon':
            ShapeDrawer.draw_pentagon(surf, 10, 10, sz-20, col)
        elif typ == 'hexagon':
            ShapeDrawer.draw_hexagon(surf, 10, 10, sz-20, col) 

        img = pygame.image.frombuffer(bytes(data), (sz, sz), 'ARGB')
        self.screen.blit(img, (x, y))

    def draw_popup(self):
        w, h = 900, 650
        px, py = (SW - w)//2, (SH - h)//2
        
        # Shadow untuk popup (efek 3D)
        shadow_offset = 8
        pygame.draw.rect(self.screen, (0, 0, 0, 180), (px + shadow_offset, py + shadow_offset, w, h))
        
        # Box popup
        pygame.draw.rect(self.screen, WHITE, (px, py, w, h))
        pygame.draw.rect(self.screen, BLACK, (px, py, w, h), 5)
        
        # STATE: PENJELASAN (hanya untuk mode pemula)
        if self.show_exp:
            self.screen.blit(self.font.render("PENJELASAN", True, (200, 0, 0)), (px + 50, py + 40))
            
            explanation_lines = self.question.current_question['explanation'].split('\n')
            for i, line in enumerate(explanation_lines):
                self.screen.blit(self.small.render(line, True, BLACK), (px + 50, py + 120 + i * 40))
            
            self.screen.blit(self.small.render("Jawaban yang benar:", True, BLACK), (px + 50, py + 300))
            self.draw_shape(self.question.current_question['answer'], px + 380, py + 280, 110)
            
            btn = pygame.Rect(px + 330, py + 520, 240, 70)
            pygame.draw.rect(self.screen, (0, 100, 200), btn)
            pygame.draw.rect(self.screen, BLACK, btn, 3)
            text = self.font.render("Coba Lagi", True, WHITE)
            self.screen.blit(text, text.get_rect(center=btn.center))
            return {'try_again': btn}
        
        # STATE: JAWABAN SALAH
        elif self.show_wrong:
            self.screen.blit(self.font.render("JAWABAN SALAH!", True, (200, 0, 0)), (px + 280, py + 150))
            
            # Icon X
            x_font = pygame.font.Font(None, 200)
            self.screen.blit(x_font.render("X", True, (200, 0, 0)), (px + 380, py + 200))
            
            # Mode pemula: ada tombol penjelasan
            if self.difficulty == 'beginner':
                # Tombol Lihat Penjelasan
                btn_explain = pygame.Rect(px + 150, py + 400, 280, 70)
                pygame.draw.rect(self.screen, (255, 150, 0), btn_explain)
                pygame.draw.rect(self.screen, BLACK, btn_explain, 3)
                text = self.small.render("Lihat Penjelasan", True, WHITE)
                self.screen.blit(text, text.get_rect(center=btn_explain.center))
                
                # Tombol Coba Lagi
                btn_retry = pygame.Rect(px + 470, py + 400, 280, 70)
                pygame.draw.rect(self.screen, (0, 150, 200), btn_retry)
                pygame.draw.rect(self.screen, BLACK, btn_retry, 3)
                text = self.small.render("Coba Lagi", True, WHITE)
                self.screen.blit(text, text.get_rect(center=btn_retry.center))
                
                return {'see_explanation': btn_explain, 'try_again': btn_retry}
            
            # Mode expert: hanya tombol coba lagi
            else:
                # Info nyawa berkurang
                lives_text = f"Nyawa tersisa: {self.current_lives}/{self.max_lives}"
                lives_surf = self.small.render(lives_text, True, (200, 0, 0))
                self.screen.blit(lives_surf, lives_surf.get_rect(center=(px + w//2, py + 320)))
                
                # Tombol Coba Lagi (atau Game Over jika nyawa habis)
                if self.current_lives > 0:
                    btn_retry = pygame.Rect(px + 310, py + 450, 280, 70)
                    pygame.draw.rect(self.screen, (0, 150, 200), btn_retry)
                    pygame.draw.rect(self.screen, BLACK, btn_retry, 3)
                    text = self.font.render("Coba Lagi", True, WHITE)
                    self.screen.blit(text, text.get_rect(center=btn_retry.center))
                    return {'try_again': btn_retry}
                else:
                    # Auto close ke game over setelah 2 detik
                    return {}
        
        # STATE: JAWABAN BENAR
        elif self.show_correct:
            self.screen.blit(self.font.render("JAWABAN BENAR!", True, (0, 200, 0)), (px + 260, py + 150))
            
            # Icon checkmark
            check_font = pygame.font.Font(None, 200)
            self.screen.blit(check_font.render("V", True, (0, 200, 0)), (px + 400, py + 200))
            
            self.screen.blit(self.small.render("Pintu berhasil dibuka!", True, BLACK), (px + 310, py + 320))
            
            # Tombol Lanjutkan
            btn = pygame.Rect(px + 300, py + 450, 300, 70)
            pygame.draw.rect(self.screen, (0, 200, 100), btn)
            pygame.draw.rect(self.screen, BLACK, btn, 3)
            text = self.font.render("Lanjutkan", True, WHITE)
            self.screen.blit(text, text.get_rect(center=btn.center))
            
            hint = self.small.render("(Tekan ENTER atau KLIK)", True, (100, 100, 100))
            self.screen.blit(hint, hint.get_rect(center=(px + w // 2, py + 560)))
            
            return {'continue': btn}
        
        # STATE: SOAL
        else:
            q = self.question.current_question
            self.screen.blit(self.font.render("BUKA PINTU DENGAN JAWAB SOAL!", True, BLACK), (px + 100, py + 30))
            
            self.draw_shape(q['shape1'], px + 200, py + 120, 110)
            self.screen.blit(self.font.render("+", True, BLACK), (px + 340, py + 150))
            self.draw_shape(q['shape2'], px + 400, py + 120, 110)
            self.screen.blit(self.font.render("=", True, BLACK), (px + 540, py + 150))
            self.screen.blit(self.font.render("?", True, (200, 0, 0)), (px + 620, py + 140))
            
            opts = []
            for i, opt in enumerate(q['options']):
                r, c = i // 2, i % 2
                bx = px + 120 + c * 380
                by = py + 320 + r * 160
                rect = pygame.Rect(bx, by, 150, 150)
                
                col = (255, 255, 100) if self.selected == opt else WHITE
                pygame.draw.rect(self.screen, col, rect)
                pygame.draw.rect(self.screen, BLACK, rect, 4)
                
                self.draw_shape(opt, bx + 25, by + 25, 100)
                opts.append((rect, opt))
            
            return {'options': opts}

    def draw_game_over(self):
        """Gambar layar game over untuk mode expert"""
        overlay = pygame.Surface((SW, SH))
        overlay.set_alpha(220)
        overlay.fill((20, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Text GAME OVER
        game_over_font = pygame.font.Font(None, 150)
        game_over_text = game_over_font.render("GAME OVER", True, (255, 50, 50))
        self.screen.blit(game_over_text, game_over_text.get_rect(center=(SW//2, SH//2 - 100)))
        
        # Text tambahan
        subtitle = self.font.render("Nyawa Anda telah habis!", True, (255, 200, 200))
        self.screen.blit(subtitle, subtitle.get_rect(center=(SW//2, SH//2 + 20)))
        
        hint = self.small.render("Tekan ESC untuk kembali ke menu", True, WHITE)
        self.screen.blit(hint, hint.get_rect(center=(SW//2, SH//2 + 100)))

    def run(self):
        wrong_answer_time = 0  # Timer untuk auto-close game over
        
        while self.running:
            self.clock.tick(FPS)
            
            # Cek apakah game over (mode expert, nyawa habis)
            if self.difficulty == 'expert' and self.current_lives <= 0 and self.show_wrong:
                if wrong_answer_time == 0:
                    wrong_answer_time = pygame.time.get_ticks()
                elif pygame.time.get_ticks() - wrong_answer_time > 2000:  # 2 detik
                    self.game_over = True
                    self.show_wrong = False
                    self.show_q = False
            
            for e in pygame.event.get():
                if e.type == QUIT or (e.type == KEYDOWN and e.key == K_ESCAPE):
                    self.running = False
                
                # Handle ENTER
                if e.type == KEYDOWN and e.key == K_RETURN:
                    if self.door_with_prompt and not self.show_q:
                        self.show_q = True
                        self.current_door = self.door_with_prompt
                        self.door_with_prompt.show_prompt = False
                    elif self.show_correct:
                        self.show_correct = False
                        self.show_q = False
                        self.selected = None
                
                # Handle klik
                if e.type == MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    
                    if self.door_with_prompt and not self.show_q:
                        bubble_rect = self.door_with_prompt.get_bubble_rect(self.camera.x, self.camera.y)
                        if bubble_rect.collidepoint(pos):
                            self.show_q = True
                            self.current_door = self.door_with_prompt
                            self.door_with_prompt.show_prompt = False
                    
                    elif self.show_q:
                        if self.show_exp:
                            if self.btn_try_again and self.btn_try_again.collidepoint(pos):
                                self.show_exp = False
                                self.show_wrong = False
                                self.selected = None
                        
                        elif self.show_wrong:
                            if self.difficulty == 'beginner':
                                if self.btn_see_explanation and self.btn_see_explanation.collidepoint(pos):
                                    self.show_wrong = False
                                    self.show_exp = True
                                elif self.btn_try_again and self.btn_try_again.collidepoint(pos):
                                    self.show_wrong = False
                                    self.selected = None
                            else:  # expert mode
                                if self.btn_try_again and self.btn_try_again.collidepoint(pos):
                                    self.show_wrong = False
                                    self.selected = None
                                    wrong_answer_time = 0
                        
                        elif self.show_correct:
                            if self.btn_continue and self.btn_continue.collidepoint(pos):
                                self.show_correct = False
                                self.show_q = False
                                self.selected = None
                        
                        else:
                            for r, opt in self.opts:
                                if r.collidepoint(pos):
                                    self.selected = opt
                                    if self.question.check_answer(opt):
                                        self.current_door.is_open = True
                                        self.current_door.show_prompt = False
                                        self.show_correct = True
                                        self.door_with_prompt = None
                                        self.question.generate_new_question()
                                    else:
                                        # Kurangi nyawa jika mode expert
                                        if self.difficulty == 'expert':
                                            self.current_lives -= 1
                                        self.show_wrong = True

            if not self.won and not self.game_over:
                k = pygame.key.get_pressed()
                dx = dy = 0
                if k[K_a] or k[K_LEFT]: dx = -1
                if k[K_d] or k[K_RIGHT]: dx = 1
                if k[K_w] or k[K_UP]: dy = -1
                if k[K_s] or k[K_DOWN]: dy = 1

                if not self.show_q:
                    self.player.move(dx, dy, self.maze, self.doors)

                self.camera.update(self.player)

                if not self.show_q:
                    door = next((d for d in self.doors if not d.is_open and d.check_collision(self.player)), None)
                    if door:
                        if self.door_with_prompt != door:
                            if self.door_with_prompt:
                                self.door_with_prompt.show_prompt = False
                            self.door_with_prompt = door
                            door.show_prompt = True
                    else:
                        if self.door_with_prompt:
                            self.door_with_prompt.show_prompt = False
                            self.door_with_prompt = None

                px = int((self.player.x + self.player.target_width // 2) // TILE_SIZE)
                py = int((self.player.y + self.player.target_height // 2) // TILE_SIZE)
                if 0 <= py < len(self.maze) and 0 <= px < len(self.maze[0]) and self.maze[py][px] == 3:
                    self.won = True

            self.screen.fill(SKY_COLOR)
            self.draw_maze()
            for d in self.doors:
                d.draw(self.screen, self.camera.x, self.camera.y)
            self.player.draw(self.screen, self.camera.x, self.camera.y)
            self.minimap.draw(self.screen, self.player, self.doors)
            
            # Gambar nyawa untuk mode expert
            self.draw_lives()

            if self.show_q:
                res = self.draw_popup()
                
                if self.show_exp:
                    self.btn_try_again = res.get('try_again')
                elif self.show_wrong:
                    if self.difficulty == 'beginner':
                        self.btn_see_explanation = res.get('see_explanation')
                    self.btn_try_again = res.get('try_again')
                elif self.show_correct:
                    self.btn_continue = res.get('continue')
                else:
                    self.opts = res.get('options', [])

            if self.won:
                overlay = pygame.Surface((SW, SH))
                overlay.set_alpha(200)
                overlay.fill(BLACK)
                self.screen.blit(overlay, (0, 0))
                win = self.font.render("SELAMAT! KAMU MENANG!", True, (0, 255, 0))
                self.screen.blit(win, win.get_rect(center=(SW//2, SH//2)))
                self.screen.blit(self.small.render("Tekan ESC untuk keluar", True, WHITE),
                               self.small.render("Tekan ESC untuk keluar", True, WHITE).get_rect(center=(SW//2, SH//2 + 80)))
            
            if self.game_over:
                self.draw_game_over()

            pygame.display.flip()

        pygame.quit()  

if __name__ == "__main__":
    menu = MainMenu()
    result = menu.run()
    
    if result == 'start':
        # Tampilkan menu level
        level_menu = LevelMenu()
        difficulty = level_menu.run()
        
        if difficulty in ['beginner', 'expert']:
            Game(difficulty).run()