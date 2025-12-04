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
from maze import maze, maze2
from mainmenu import MainMenu
from levelmenu import LevelMenu, LevelGraphics
from infopage import InfoPage  
from endgamedrawer import endgameover
from endgamedrawerwin import endgamewin
from audio_manager import get_audio_manager

ASSETS_PATH = r"E:\Semester 3\Grafkom\Projek_Grafkom\assets"
os.makedirs(ASSETS_PATH, exist_ok=True)
pygame.init()
info = pygame.display.Info()
SW, SH = info.current_w, info.current_h
TILE_SIZE = 180
FPS = 60

SKY_COLOR = (50, 50, 70)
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

if not os.path.exists (os.path.join(ASSETS_PATH, "endgame_over.png")):
    print("Membuat end game over")
    import endgamedrawer
    endgamedrawer.endgameover()

if not os.path.exists (os.path.join(ASSETS_PATH, "endgamewin.png")):
    print("Membuat end game winr")
    import endgamedrawerwin
    endgamedrawerwin.endgamewin()

class Game:
    def __init__(self, difficulty='beginner'):
        self.screen = pygame.display.set_mode((SW, SH), FULLSCREEN)
        self.audio = get_audio_manager()
        # self.audio.play_music('game')  
        self.is_walking = False 
        pygame.display.set_caption("LABIRIN BANGUN DATAR")
        self.clock = pygame.time.Clock()
        self.difficulty = difficulty
        

        # Load & scale textures
        self.floor_img = pygame.transform.smoothscale(
            pygame.image.load(os.path.join(ASSETS_PATH, "floor.png")).convert_alpha(),
            (TILE_SIZE, TILE_SIZE)
        )
        self.wall_img = pygame.transform.smoothscale(
            pygame.image.load(os.path.join(ASSETS_PATH, "wall.png")).convert_alpha(),
            (TILE_SIZE, TILE_SIZE)
        )
        self.goal_img = pygame.transform.smoothscale(
            pygame.image.load(os.path.join(ASSETS_PATH, "goal.png")).convert_alpha(),
            (TILE_SIZE, TILE_SIZE)
        )

        if difficulty == 'beginner':
            self.maze = maze2  
        else:
            self.maze = maze  

        self.player = Player(TILE_SIZE + 30, TILE_SIZE + 30, TILE_SIZE)
        self.doors = [Door(x, y, TILE_SIZE) for y, row in enumerate(self.maze) for x, cell in enumerate(row) if cell == 2]
        self.question = Question()
        self.camera = Camera(SW, SH, len(self.maze[0]), len(self.maze), TILE_SIZE)
        self.minimap = Minimap(self.maze, SW, SH, TILE_SIZE) 

        self.font = pygame.font.Font(None, 50)
        self.small = pygame.font.Font(None, 36)

        self.show_q = self.show_wrong = self.show_exp = self.show_correct = False
        self.selected = None
        self.running = True
        self.won = self.game_over = False
        self.current_door = None
        self.door_with_prompt = None
        self.opts = []
        self.btn_try_again = self.btn_see_explanation = self.btn_continue = None

        self.max_lives = 3
        self.current_lives = 3 if difficulty == 'expert' else 999

        self.wrong_answer_time = 0

        try:
            self.win_screen = pygame.image.load(os.path.join(ASSETS_PATH, "endgamewin.png")).convert_alpha()
            self.lose_screen = pygame.image.load(os.path.join(ASSETS_PATH, "endgame_over.png")).convert_alpha()
        except Exception as e:
            print("Gambar endgame tidak ditemukan:", e)
            self.win_screen = self.lose_screen = None

        # Endgame state
        self.show_endgame_screen = False
        self.endgame_type = None          
        self.endgame_selection = 0      

    def draw_lives(self):
        if self.difficulty != 'expert': return
        heart_size = 50
        spacing = 60
        start_x = SW - 250
        start_y = 30
        padding = 20
        overlay = pygame.Surface((spacing * 3 + padding * 2, heart_size + padding * 2), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (start_x - padding, start_y - padding))

        for i in range(self.max_lives):
            data = bytearray(heart_size * heart_size * 4)
            surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, heart_size, heart_size)
            LevelGraphics.draw_heart(surf, 0, 0, heart_size, (220, 50, 70), i >= self.current_lives)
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
        if typ == 'circle': ShapeDrawer.draw_circle(surf, 10, 10, (sz-20)//2, col)
        elif typ == 'triangle': ShapeDrawer.draw_triangle(surf, 10, 10, sz-20, col)
        elif typ == 'square': ShapeDrawer.draw_square(surf, 10, 10, sz-20, col)
        elif typ == 'rectangle': ShapeDrawer.draw_rectangle(surf, 10, 10, sz-20, sz//2 - 10, col)
        elif typ == 'trapezoid': ShapeDrawer.draw_trapezoid(surf, 10, 10, sz-20, col)
        elif typ == 'pentagon': ShapeDrawer.draw_pentagon(surf, 10, 10, sz-20, col)
        elif typ == 'hexagon': ShapeDrawer.draw_hexagon(surf, 10, 10, sz-20, col)
        img = pygame.image.frombuffer(bytes(data), (sz, sz), 'ARGB')
        self.screen.blit(img, (x, y))

    def draw_popup(self):
        w, h = 900, 650
        px, py = (SW - w)//2, (SH - h)//2
        shadow = pygame.Surface((w, h), pygame.SRCALPHA)
        shadow.fill((0, 0, 0, 180))
        self.screen.blit(shadow, (px + 8, py + 8))
        pygame.draw.rect(self.screen, WHITE, (px, py, w, h))
        pygame.draw.rect(self.screen, BLACK, (px, py, w, h), 5)

        if self.show_exp:
            self.screen.blit(self.font.render("PENJELASAN", True, (200, 0, 0)), (px + 50, py + 40))
            lines = self.question.current_question['explanation'].split('\n')
            for i, line in enumerate(lines):
                self.screen.blit(self.small.render(line, True, BLACK), (px + 50, py + 120 + i * 40))
            self.screen.blit(self.small.render("Jawaban yang benar:", True, BLACK), (px + 50, py + 300))
            self.draw_shape(self.question.current_question['answer'], px + 380, py + 280, 110)
            btn = pygame.Rect(px + 330, py + 520, 240, 70)
            pygame.draw.rect(self.screen, (0, 100, 200), btn)
            pygame.draw.rect(self.screen, BLACK, btn, 3)
            txt = self.font.render("Coba Lagi", True, WHITE)
            self.screen.blit(txt, txt.get_rect(center=btn.center))
            return {'try_again': btn}

        elif self.show_wrong:
            self.screen.blit(self.font.render("JAWABAN SALAH!", True, (200, 0, 0)), (px + 280, py + 150))
            xfont = pygame.font.Font(None, 200)
            self.screen.blit(xfont.render("X", True, (200, 0, 0)), (px + 380, py + 200))

            if self.difficulty == 'beginner':
                btn_exp = pygame.Rect(px + 150, py + 400, 280, 70)
                pygame.draw.rect(self.screen, (255, 150, 0), btn_exp)
                pygame.draw.rect(self.screen, BLACK, btn_exp, 3)
                self.screen.blit(self.small.render("Lihat Penjelasan", True, WHITE),
                                self.small.render("Lihat Penjelasan", True, WHITE).get_rect(center=btn_exp.center))

                btn_retry = pygame.Rect(px + 470, py + 400, 280, 70)
                pygame.draw.rect(self.screen, (0, 150, 200), btn_retry)
                pygame.draw.rect(self.screen, BLACK, btn_retry, 3)
                self.screen.blit(self.small.render("Coba Lagi", True, WHITE),
                                self.small.render("Coba Lagi", True, WHITE).get_rect(center=btn_retry.center))
                return {'see_explanation': btn_exp, 'try_again': btn_retry}
            else:
                txt = f"Nyawa tersisa: {self.current_lives}/{self.max_lives}"
                self.screen.blit(self.small.render(txt, True, (200, 0, 0)),
                                self.small.render(txt, True, (200, 0, 0)).get_rect(center=(px + w//2, py + 320)))
                if self.current_lives > 0:
                    btn_retry = pygame.Rect(px + 310, py + 450, 280, 70)
                    pygame.draw.rect(self.screen, (0, 150, 200), btn_retry)
                    pygame.draw.rect(self.screen, BLACK, btn_retry, 3)
                    txt = self.font.render("Coba Lagi", True, WHITE)
                    self.screen.blit(txt, txt.get_rect(center=btn_retry.center))
                    return {'try_again': btn_retry}
                return {}

        elif self.show_correct:
            self.screen.blit(self.font.render("JAWABAN BENAR!", True, (0, 200, 0)), (px + 260, py + 150))
            cf = pygame.font.Font(None, 200)
            self.screen.blit(cf.render("V", True, (0, 200, 0)), (px + 400, py + 200))
            self.screen.blit(self.small.render("Pintu berhasil dibuka!", True, BLACK), (px + 310, py + 320))
            btn = pygame.Rect(px + 300, py + 450, 300, 70)
            pygame.draw.rect(self.screen, (0, 200, 100), btn)
            pygame.draw.rect(self.screen, BLACK, btn, 3)
            txt = self.font.render("Lanjutkan", True, WHITE)
            self.screen.blit(txt, txt.get_rect(center=btn.center))
            hint = self.small.render("(Tekan ENTER atau KLIK)", True, (100, 100, 100))
            self.screen.blit(hint, hint.get_rect(center=(px + w//2, py + 560)))
            return {'continue': btn}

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
        overlay = pygame.Surface((SW, SH))
        overlay.set_alpha(220)
        overlay.fill((20, 0, 0))
        self.screen.blit(overlay, (0, 0))

        go = pygame.font.Font(None, 150).render("GAME OVER", True, (255, 50, 50))
        self.screen.blit(go, go.get_rect(center=(SW//2, SH//2 - 100)))

        sub = self.font.render("Nyawa Anda telah habis!", True, (255, 200, 200))
        self.screen.blit(sub, sub.get_rect(center=(SW//2, SH//2 + 20)))

        hint = self.small.render("Tekan ENTER atau KLIK untuk melanjutkan...", True, WHITE)
        self.screen.blit(hint, hint.get_rect(center=(SW//2, SH//2 + 100)))

    def run(self):
        self.running = True

        while self.running:
            self.clock.tick(FPS)

            for e in pygame.event.get():
                if e.type == QUIT:
                    return 'quit'

                if e.type == KEYDOWN and e.key == K_ESCAPE:
                    if self.show_q:
                        self.show_q = self.show_wrong = self.show_correct = self.show_exp = False
                        self.selected = None
                        if self.door_with_prompt:
                            self.door_with_prompt.show_prompt = False
                    else:
                        self.audio.stop_music()  
                        if self.is_walking:
                            self.audio.stop_sound('walk')
                        return 'menu'

                if (self.won or self.game_over) and not self.show_endgame_screen:
                    if e.type == MOUSEBUTTONDOWN or (e.type == KEYDOWN and e.key == K_RETURN):
                        self.show_endgame_screen = True
                        self.endgame_type = "win" if self.won else "lose"
                    continue 

                if self.show_endgame_screen and self.endgame_type == "lose":
                    if e.type == KEYDOWN:
                        if e.key in (K_UP, K_DOWN, K_w, K_s):
                            self.endgame_selection = 1 - self.endgame_selection
                        if e.key == K_RETURN:
                            if self.endgame_selection == 0:
                                return 'restart'         
                            else:
                                self.running = False    
                    continue  

                if self.show_endgame_screen:
                    continue

                if e.type == KEYDOWN and e.key == K_RETURN:
                    if self.door_with_prompt and not self.show_q:
                        self.show_q = True
                        self.current_door = self.door_with_prompt
                        self.door_with_prompt.show_prompt = False
                    elif self.show_correct:
                        self.show_correct = self.show_q = False
                        self.selected = None

                if e.type == MOUSEBUTTONDOWN and e.button == 1:
                    pos = pygame.mouse.get_pos()
                    if self.door_with_prompt and not self.show_q:
                        bubble = self.door_with_prompt.get_bubble_rect(self.camera.x, self.camera.y)
                        if bubble.collidepoint(pos):
                            self.audio.play_sound('click') 
                            self.show_q = True
                            self.current_door = self.door_with_prompt
                            self.door_with_prompt.show_prompt = False
                    elif self.show_q:
                        if self.show_exp and self.btn_try_again and self.btn_try_again.collidepoint(pos):
                            self.show_exp = self.show_wrong = False
                            self.selected = None
                        elif self.show_wrong:
                            if self.difficulty == 'beginner':
                                if self.btn_see_explanation and self.btn_see_explanation.collidepoint(pos):
                                    self.show_wrong = False
                                    self.show_exp = True
                                elif self.btn_try_again and self.btn_try_again.collidepoint(pos):
                                    self.show_wrong = False
                                    self.selected = None
                            else:
                                if self.btn_try_again and self.btn_try_again.collidepoint(pos):
                                    self.show_wrong = False
                                    self.selected = None
                                    self.wrong_answer_time = 0
                        elif self.show_correct and self.btn_continue and self.btn_continue.collidepoint(pos):
                            self.show_correct = self.show_q = False
                            self.selected = None
                        else:
                            for rect, opt in self.opts:
                                if rect.collidepoint(pos):
                                    self.selected = opt
                                    if self.question.check_answer(opt):
                                        self.current_door.is_open = True
                                        self.current_door.show_prompt = False
                                        self.show_correct = True
                                        self.audio.play_sound('correct') 
                                        self.audio.play_sound('door_open')
                                        self.door_with_prompt = None
                                        self.question.generate_new_question()
                                    else:
                                        if self.difficulty == 'expert':
                                            self.current_lives -= 1
                                        self.show_wrong = True
                                        self.audio.play_sound('wrong')

            if self.difficulty == 'expert' and self.current_lives <= 0 and self.show_wrong:
                if self.wrong_answer_time == 0:
                    self.wrong_answer_time = pygame.time.get_ticks()
                elif pygame.time.get_ticks() - self.wrong_answer_time > 2000:
                    self.game_over = True
                    self.audio.play_sound('lose')  
                    self.audio.stop_music()
                    self.show_wrong = self.show_q = self.show_correct = self.show_exp = False
                    self.selected = None
                    if self.door_with_prompt:
                        self.door_with_prompt.show_prompt = False
                        self.door_with_prompt = None

            if not self.won and not self.game_over:
                keys = pygame.key.get_pressed()
                dx = dy = 0
                if keys[K_a] or keys[K_LEFT]: dx = -1
                if keys[K_d] or keys[K_RIGHT]: dx = 1
                if keys[K_w] or keys[K_UP]: dy = -1
                if keys[K_s] or keys[K_DOWN]: dy = 1

                if not self.show_q:
                    self.player.move(dx, dy, self.maze, self.doors)
                    if dx != 0 or dy != 0:
                        if not self.is_walking:
                            self.audio.play_sound('walk', loops=-1) 
                            self.is_walking = True
                    else:
                        if self.is_walking:
                            self.audio.stop_sound('walk')
                            self.is_walking = False

                self.camera.update(self.player)

                if not self.show_q:
                    door = next((d for d in self.doors if not d.is_open and d.check_collision(self.player)), None)
                    if door and self.door_with_prompt != door:
                        if self.door_with_prompt:
                            self.door_with_prompt.show_prompt = False
                        self.door_with_prompt = door
                        door.show_prompt = True
                    elif not door and self.door_with_prompt:
                        self.door_with_prompt.show_prompt = False
                        self.door_with_prompt = None

                px = int((self.player.x + self.player.target_width // 2) // TILE_SIZE)
                py = int((self.player.y + self.player.target_height // 2) // TILE_SIZE)
                if 0 <= py < len(self.maze) and 0 <= px < len(self.maze[0]) and self.maze[py][px] == 3:
                    if not self.won:
                        self.won = True
                        self.audio.play_sound('win') 
                        self.audio.stop_music()

            self.screen.fill(SKY_COLOR)
            self.draw_maze()
            for d in self.doors:
                d.draw(self.screen, self.camera.x, self.camera.y)
            self.player.draw(self.screen, self.camera.x, self.camera.y)
            self.minimap.draw(self.screen, self.player, self.doors)
            self.draw_lives()

            if self.show_q and not self.won and not self.game_over:
                res = self.draw_popup()
                self.btn_try_again = res.get('try_again')
                self.btn_see_explanation = res.get('see_explanation')
                self.btn_continue = res.get('continue')
                self.opts = res.get('options', [])

            if self.won and not self.show_endgame_screen:
                overlay = pygame.Surface((SW, SH))
                overlay.set_alpha(200)
                overlay.fill(BLACK)
                self.screen.blit(overlay, (0, 0))
                win_txt = self.font.render("SELAMAT! KAMU MENANG!", True, (0, 255, 0))
                self.screen.blit(win_txt, win_txt.get_rect(center=(SW//2, SH//2 - 50)))
                hint = self.small.render("Tekan ENTER atau KLIK untuk melihat hasil akhir...", True, WHITE)
                self.screen.blit(hint, hint.get_rect(center=(SW//2, SH//2 + 50)))

            if self.game_over and not self.show_endgame_screen:
                self.draw_game_over()

            if self.show_endgame_screen:
                if self.endgame_type == "win" and self.win_screen:
                    img = self.win_screen
                elif self.endgame_type == "lose" and self.lose_screen:
                    img = self.lose_screen
                else:
                    img = None

                if img:
                    scaled = pygame.transform.smoothscale(img, (SW, SH))
                    self.screen.blit(scaled, (0, 0))

                    if self.endgame_type == "lose":
                        scale_x = SW / 800  
                        scale_y = SH / 400  
                        
                        base_x = 340 * scale_x
                        yes_y = 215 * scale_y  
                        no_y = 245 * scale_y   
                        
                        arrow_x = base_x
                        arrow_y = yes_y if self.endgame_selection == 0 else no_y
                        
                        arrow_font = pygame.font.Font(None, int(50 * scale_y))
                        arrow = arrow_font.render(">", True, (255, 255, 0))
                        self.screen.blit(arrow, (arrow_x, arrow_y))

            pygame.display.flip()

        return 'quit'


if __name__ == "__main__":
    while True:
        # Tampilkan Main Menu
        menu = MainMenu()
        action = menu.run()
        
        # Jika user quit dari main menu
        if action == 'quit':
            break
        
        # Jika user klik About
        elif action == 'about':
            about_page = InfoPage('about')
            result = about_page.run()
            # Setelah selesai lihat about, kembali ke main menu
            continue
        
        # Jika user klik Team
        elif action == 'team':
            team_page = InfoPage('team')
            result = team_page.run()
            # Setelah selesai lihat team, kembali ke main menu
            continue
        
        # Jika user klik Start
        elif action == 'start':
            level_menu = LevelMenu()
            difficulty = level_menu.run()
            
            if difficulty not in ['beginner', 'expert']:
                continue
            
            while True:
                game = Game(difficulty)
                result = game.run()
                
                if result == 'restart':
                    continue
                elif result == 'menu':
                    # Kembali ke main menu
                    break
                elif result == 'quit':
                    pygame.quit()
                    exit()
                else:
                    break

    pygame.quit()