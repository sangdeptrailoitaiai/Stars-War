import pygame
import os
from parameters import *

class GameObject:
    def __init__(self, game, x, y, image_path, scale=None):
        self.game = game
        self.x = x
        self.y = y
        # Handle image path properly
        if not os.path.isabs(image_path):
            image_path = os.path.join(SCRIPT_DIR, image_path)
        self.image = pygame.image.load(image_path).convert_alpha()
        if scale:
            self.image = pygame.transform.scale(self.image, scale)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.exploding = False
        self.explosion_frame = 0

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        if self.exploding:
            if self.explosion_frame < len(EXPLOSION_FRAMES):
                self.image = pygame.transform.scale(
                    EXPLOSION_FRAMES[self.explosion_frame], (self.width, self.height)
                )
                self.game.display_surface.blit(self.image, (self.x, self.y))
                self.explosion_frame += 1
            else:
                return False 
        else:
            self.game.display_surface.blit(self.image, (self.x, self.y))
        return True