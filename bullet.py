from gameobject import *

class Bullet(GameObject):
    def __init__(self, game, x, y, image_path, dx=0, dy=-1, speed=BULLET_SPEED):
        super().__init__(game, x, y, image_path, scale=(10, 30))
        self.dx = dx
        self.dy = dy
        self.speed = speed

    def move(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed
        return 0 <= self.x <= DISPLAY_WIDTH and 0 <= self.y <= DISPLAY_HEIGHT