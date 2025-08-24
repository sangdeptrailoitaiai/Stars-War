from gameobject import *
import time
from bullet import *

class Boss(GameObject):
    def __init__(self, game):
        super().__init__(game, DISPLAY_WIDTH // 2 - 100, 50, 'image/Boss/attack/4.png', scale=(100, 100))
        self.health = 100
        self.bullets = []
        self.bullet_image = 'image/bulletboss2.png'
        self.attack_frames = [pygame.image.load(f'image//Boss/attack/{i}.png') for i in range(5)]
        self.explode_frames = [pygame.image.load(f'image/Boss/death/{i}.png') for i in range(6)]
        self.attack_index = 0
        self.direction = 1      # Ban đầu di chuyển sang phải
        self.speed = 5
        self.last_shoot_time = time.time()      # Kiểm soát tần suất bắn

    def move(self):
        self.x += self.speed * self.direction
        if self.x <= 0 or self.x >= DISPLAY_WIDTH - self.width:
            self.direction *= -1        # Đổi hướng khi chạm biên

    def shoot(self):
        current_time = time.time()
        if current_time - self.last_shoot_time < 3:     # Tần suất: 1 lần bắn mỗi 3 giây
            return

        self.last_shoot_time = current_time      # Cập nhật thời gian bắn mới nhất

        offsets = [-2, -1, 0, 1, 2] 
        for dx in offsets:
            bullet = Bullet(
                self.game,
                self.x + self.width // 2,       # Vị trí bắn ra từ giữa Boss
                self.y + self.height,           # Vị trí bắn ra từ đầu Boss
                self.bullet_image,              # Ảnh đạn 
                dx=dx * 0.3,                    # Góc lệch nhẹ
                dy=1,                           # Đạn bay thẳng xuống
                speed=2                         # Tốc độ
            )
            self.bullets.append(bullet)

    def draw_attack(self):
        self.image = pygame.transform.scale(self.attack_frames[self.attack_index % len(self.attack_frames)], (self.width, self.height))
        self.attack_index += 1

    def draw_explosion(self):
        if self.explosion_frame < len(self.explode_frames):
            self.image = pygame.transform.scale(self.explode_frames[self.explosion_frame], (self.width, self.height))
            self.explosion_frame += 1
        else:
            return False  
        return True

    def update(self, players):
        self.move()
        self.shoot()
        self.draw_attack()
        for bullet in self.bullets[:]:
            if bullet.move():
                bullet.draw()
                for player in players:
                    if bullet.rect().colliderect(player.rect()):
                        BOOM_SOUND.play()
                        player.exploding = True
                        self.bullets.remove(bullet)
            else:
                self.bullets.remove(bullet)
        self.draw()