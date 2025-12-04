import pygame
import os

ASSETS_PATH = r"E:\Semester 3\Grafkom\Projek_Grafkom\assets"

class AudioManager:
    def __init__(self):
        pygame.mixer.init()
        
        self.music_volume = 0.2 
        self.sfx_volume = 0.5   
        
        self.sounds = {}
        
        self.load_sounds()
        
        self.current_music = None
    
    def load_sounds(self):
        """Load semua sound effects yang tersedia"""
        sound_files = {
            'walk': 'walk.mp3',           
            'door_open': 'door_open.mp3',
            'correct': 'correct.mp3',     
            'wrong': 'wrong.mp3',          
            'click': 'click.mp3',         
            'win': 'win.mp3',              
            'lose': 'lose.mp3'            
        }
        
        for sound_name, filename in sound_files.items():
            sound_path = os.path.join(ASSETS_PATH, filename)
            if os.path.exists(sound_path):
                try:
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                    self.sounds[sound_name].set_volume(self.sfx_volume)
                    print(f"Loaded sound: {sound_name}")
                except Exception as e:
                    print(f"Failed to load {sound_name}: {e}")
            else:
                print(f"Sound file not found: {sound_path}")
    
    def play_sound(self, sound_name, loops=0):
        """
        Play sound effect
        sound_name: nama sound effect
        loops: jumlah loop (-1 untuk infinite loop)
        """
        if sound_name in self.sounds:
            self.sounds[sound_name].play(loops=loops)
    
    def stop_sound(self, sound_name):
        """Stop specific sound effect"""
        if sound_name in self.sounds:
            self.sounds[sound_name].stop()
    
    def play_music(self, music_name, loops=-1):
        """
        Play background music
        music_name: 'menu' atau 'game'
        loops: -1 untuk loop tak terbatas
        """
        music_files = {
            'menu': 'menu_music.mp3',
            'game': 'game_music.mp3'
        }
        
        if music_name in music_files:
            music_path = os.path.join(ASSETS_PATH, music_files[music_name])
            
            if os.path.exists(music_path):
                try:
                    if self.current_music != music_name:
                        pygame.mixer.music.stop()
                        pygame.mixer.music.load(music_path)
                        pygame.mixer.music.set_volume(self.music_volume)
                        pygame.mixer.music.play(loops=loops)
                        self.current_music = music_name
                        print(f"Playing music: {music_name}")
                except Exception as e:
                    print(f"Failed to play music {music_name}: {e}")
            else:
                print(f"Music file not found: {music_path}")
    
    def stop_music(self):
        """Stop background music"""
        pygame.mixer.music.stop()
        self.current_music = None
    
    def pause_music(self):
        """Pause background music"""
        pygame.mixer.music.pause()
    
    def unpause_music(self):
        """Unpause background music"""
        pygame.mixer.music.unpause()
    
    def set_music_volume(self, volume):
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
    
    def set_sfx_volume(self, volume):
        self.sfx_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume)
    
    def cleanup(self):
        self.stop_music()
        for sound in self.sounds.values():
            sound.stop()


_audio_manager = None

def get_audio_manager():
    global _audio_manager
    if _audio_manager is None:
        _audio_manager = AudioManager()
    return _audio_manager