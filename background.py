import pygame
from parameters import *

class Background:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = 1.5
        self.img = pygame.transform.scale(BGIMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))

    def move(self):
        self.y += self.speed
        if self.y >= DISPLAY_HEIGHT:
            self.y = 0

    def draw(self, surface):
        surface.blit(self.img, (self.x, self.y))
        if self.y > 0:
            surface.blit(self.img, (self.x, self.y - DISPLAY_HEIGHT))