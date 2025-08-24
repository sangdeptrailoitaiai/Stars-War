import pygame
import os

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

FRAME_REFRESH_RATE = 30
DISPLAY_WIDTH = 1024
DISPLAY_HEIGHT = 600
WHITE = (255, 255, 255)
BACKGROUND_COLOR = (0, 0, 0)
FONT_PATH = os.path.join(SCRIPT_DIR, 'static/Orbitron-Bold.ttf')

STARSHIP_SPEED = 10
BULLET_SPEED = 15

# Load images with proper path handling
try:
    EXPLOSION_FRAMES = [pygame.image.load(os.path.join(SCRIPT_DIR, f'image/Explosion/explosion{i}.png')) for i in range(9)]
    BGIMG = pygame.image.load(os.path.join(SCRIPT_DIR, 'image/background2.png'))
    MENU_BG_IMG = pygame.image.load(os.path.join(SCRIPT_DIR, 'image/menubackground.jpg'))
except pygame.error as e:
    print(f"Error loading images: {e}")
    # Fallback: create empty surfaces
    EXPLOSION_FRAMES = [pygame.Surface((50, 50)) for _ in range(9)]
    BGIMG = pygame.Surface((DISPLAY_WIDTH, DISPLAY_HEIGHT))
    MENU_BG_IMG = pygame.Surface((DISPLAY_WIDTH, DISPLAY_HEIGHT))

BULLET1_IMG = os.path.join(SCRIPT_DIR, 'image/bullet1.png')
BULLET3_IMG = os.path.join(SCRIPT_DIR, 'image/bullet3.png')

try:
    pygame.mixer.init()
    LAZER_SOUND = pygame.mixer.Sound(os.path.join(SCRIPT_DIR, 'image/Sound/lazersound.mp3'))
    BOOM_SOUND = pygame.mixer.Sound(os.path.join(SCRIPT_DIR, 'image/Sound/boomsound.mp3'))
except pygame.error as e:
    print("Error initializing the mixer or loading sounds:", e)