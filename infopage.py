import pygame
from pygame.locals import *

pygame.init()
info = pygame.display.Info()
SW, SH = info.current_w, info.current_h
FPS = 60

class InfoPage:
    def __init__(self, page_type='about'):
        self.screen = pygame.display.set_mode((SW, SH), FULLSCREEN)
        self.clock = pygame.time.Clock()
        self.page_type = page_type
        
        self.font_title = pygame.font.Font(None, 80)
        self.font_subtitle = pygame.font.Font(None, 50)
        self.font_text = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        self.running = True

    def draw_wrapped_text(self, text, font, color, x, y, max_width, line_spacing=5):
        words = text.split(' ')
        lines = []
        current = ""
        for word in words:
            test = current + word + " "
            if font.size(test)[0] < max_width:
                current = test
            else:
                lines.append(current.strip())
                current = word + " "
        if current:
            lines.append(current.strip())

        current_y = y
        for line in lines:
            surf = font.render(line, True, color)
            self.screen.blit(surf, (x, current_y))
            current_y += font.get_height() + line_spacing

    def draw_background(self):
        for i in range(SH):
            ratio = i / SH
            r = int(25 + (45 - 25) * ratio)
            g = int(25 + (60 - 25) * ratio)
            b = int(70 + (100 - 70) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, i), (SW, i))
   
    def draw_about_content(self):
        title = self.font_title.render("TENTANG GEOMAZE", True, (255, 220, 100))
        title_rect = title.get_rect(center=(SW // 2, 100))
        shadow = self.font_title.render("TENTANG GEOMAZE", True, (0, 0, 0))
        self.screen.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
        self.screen.blit(title, title_rect)
       
        box_width = 1100       
        box_height = 680
        box_x = (SW - box_width) // 2
        box_y = 180
       
        pygame.draw.rect(self.screen, (0, 0, 0), (box_x + 5, box_y + 5, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (40, 50, 80), (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (100, 150, 200), (box_x, box_y, box_width, box_height), 4, border_radius=15)
       
        content = [
            ("CARA BERMAIN:", self.font_subtitle, (255, 200, 100), 230),
            ("", None, None, 0),
            ("1. TUJUAN PERMAINAN", self.font_text, (150, 220, 255), 300),
            (" Jelajahi seluruh labirin melewati rintangan pintu yang harus dibuka dengan cara menjawab pertanyaan", self.font_small, (200, 200, 220), 335),
            ("", None, None, 0),
            ("2. KONTROL GAME", self.font_text, (150, 220, 255), 385),
            (" • Gunakan tombol WASD atau Arrow Keys untuk bergerak", self.font_small, (200, 200, 220), 420),
            (" • Tekan ENTER atau KLIK untuk membuka soal di pintu", self.font_small, (200, 200, 220), 455),
            (" • Tekan ESC untuk kembali ke menu", self.font_small, (200, 200, 220), 490),
            ("", None, None, 0),
            ("3. MEKANISME PERMAINAN", self.font_text, (150, 220, 255), 530),
            (" • Setiap pintu membutuhkan jawaban soal geometri", self.font_small, (200, 200, 220), 565),
            (" • Contoh Soal: Bentuk A + Bentuk B = Bentuk C", self.font_small, (200, 200, 220), 600),
            (" • Pilih jawaban yang tepat untuk membuka pintu", self.font_small, (200, 200, 220), 635),
            ("", None, None, 0),
            ("4. MODE KESULITAN", self.font_text, (150, 220, 255), 675),
            (" • PEMULA:Ukuran labirin lebih kecil, Bebas bereksplorasi dan menjawab soal. jika salah dalam menjawab maka akan ada fitur untuk melihat penjelasan jawabann dari soal tersebut", self.font_small, (200, 200, 220), 710),
            (" • SEPUH: Ukuran Labirin Lebih besar, dan diberikan 3 nyawa, dimana nyawa akan berkurang jika salah dalam menjawab pertanyaan serta tidak ada penjelasan jawaban", self.font_small, (200, 200, 220), 760),
        ]
       
        for text, font, color, y_pos in content:
            if font and text.strip():  
                if "PEMULA:" in text or "SEPUH:" in text:
                    self.draw_wrapped_text(text.strip(), font, color, box_x + 30, y_pos, box_width - 60)
                else:
                    text_surf = font.render(text, True, color)
                    self.screen.blit(text_surf, (box_x + 30, y_pos))
   
    def draw_team_content(self):
        title = self.font_title.render("TIM PENGEMBANG", True, (255, 220, 100))
        title_rect = title.get_rect(center=(SW // 2, 100))
        shadow = self.font_title.render("TIM PENGEMBANG", True, (0, 0, 0))
        self.screen.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
        self.screen.blit(title, title_rect)
       
        box_width = 900
        box_height = 650
        box_x = (SW - box_width) // 2
        box_y = 180
       
        pygame.draw.rect(self.screen, (0, 0, 0), (box_x + 5, box_y + 5, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (40, 50, 80), (box_x, box_y, box_width, box_height), border_radius=15)
        pygame.draw.rect(self.screen, (100, 150, 200), (box_x, box_y, box_width, box_height), 4, border_radius=15)
       
        project_title = self.font_subtitle.render("GEOMAZE - Geometric Maze Adventure", True, (100, 220, 255))
        self.screen.blit(project_title, project_title.get_rect(center=(SW // 2, 240)))
       
        course = self.font_text.render("Proyek Grafika Komputer - Semester 3", True, (200, 200, 220))
        self.screen.blit(course, course.get_rect(center=(SW // 2, 290)))
       
        pygame.draw.line(self.screen, (100, 150, 200),
                        (box_x + 100, 330), (box_x + box_width - 100, 330), 3)
       
        team_title = self.font_subtitle.render("ANGGOTA TIM:", True, (255, 200, 100))
        self.screen.blit(team_title, (box_x + 50, 360))
       
        team_members = [
            {"nama": "Nayla Alya Namira", "nim": "NIM: 242410103004"},
            {"nama": "Sefia Maharani", "nim": "NIM: 2424101030151"},
            {"nama": "Rivat Defryanto", "nim": "NIM: 242410103050"},
        ]
       
        y_start = 430
        spacing = 120
       
        for i, member in enumerate(team_members):
            y_pos = y_start + (i * spacing)
           
            member_box_x = box_x + 80
            member_box_width = box_width - 160
           
            pygame.draw.rect(self.screen, (30, 40, 60),
                           (member_box_x, y_pos, member_box_width, 100), border_radius=10)
            pygame.draw.rect(self.screen, (80, 120, 180),
                           (member_box_x, y_pos, member_box_width, 100), 3, border_radius=10)
           
            nama_surf = self.font_text.render(member["nama"], True, (255, 220, 150))
            self.screen.blit(nama_surf, (member_box_x + 20, y_pos + 15))
           
            nim_surf = self.font_small.render(member["nim"], True, (180, 200, 220))
            self.screen.blit(nim_surf, (member_box_x + 20, y_pos + 50))
           
       
        footer = self.font_small.render("Universitas Jember - 2025", True, (150, 150, 180))
        self.screen.blit(footer, footer.get_rect(center=(SW // 2, box_y + box_height - 30)))
   
    def draw_back_button(self):
        hint = self.font_text.render("Tekan ESC atau BACKSPACE untuk kembali", True, (180, 180, 200))
        self.screen.blit(hint, hint.get_rect(center=(SW // 2, SH - 50)))
   
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
                return 'quit'
           
            if event.type == KEYDOWN:
                if event.key in (K_ESCAPE, K_BACKSPACE):
                    self.running = False
                    return 'back'
       
        return None
   
    def run(self):
        while self.running:
            self.clock.tick(FPS)
           
            action = self.handle_events()
            if action:
                return action
           
            self.draw_background()
           
            if self.page_type == 'about':
                self.draw_about_content()
            elif self.page_type == 'team':
                self.draw_team_content()
           
            self.draw_back_button()
           
            pygame.display.flip()
       
        return 'back'

if __name__ == "__main__":
    page = InfoPage('about')
    page.run()
   
    page = InfoPage('team')
    page.run()
   
    pygame.quit()