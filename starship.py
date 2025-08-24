from gameobject import *
from bullet import *

class Starship(GameObject):
    def __init__(self, game, x, y, image_path, controls, bullet_image):
        super().__init__(game, x, y, image_path, scale=(60, 60))
        self.controls = controls
        self.bullet_image = bullet_image
        self.bullets = []

    def move(self, keys):
        if keys[self.controls['up']] and self.y > 0:
            self.y -= STARSHIP_SPEED
        if keys[self.controls['down']] and self.y < DISPLAY_HEIGHT - self.height:
            self.y += STARSHIP_SPEED
        if keys[self.controls['left']] and self.x > 0:
            self.x -= STARSHIP_SPEED
        if keys[self.controls['right']] and self.x < DISPLAY_WIDTH - self.width:
            self.x += STARSHIP_SPEED

    def shoot(self):
        bullet = Bullet(self.game, self.x + self.width // 2, self.y, self.bullet_image)
        self.bullets.append(bullet)