from gameobject import *
import random

class Meteor(GameObject):
    def __init__(self, game, image_path):
        x = random.randint(0, DISPLAY_WIDTH - 50)
        y = random.randint(-200, -50)
        super().__init__(game, x, y, image_path, scale = (60,60))
        self.speed = random.randint(3, 7)

    def move_down(self):
        if not self.exploding:
            self.y += self.speed
            if self.y > DISPLAY_HEIGHT:
                self.y = random.randint(-200, -50)
                self.x = random.randint(0, DISPLAY_WIDTH - 50)