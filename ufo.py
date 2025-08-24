from gameobject import *
import random
from bullet import *

class UFO(GameObject):
    def __init__(self, game, image_path, bullet_image):
        x = random.randint(0, DISPLAY_WIDTH - 70)
        y = random.randint(20, 100)                                 # UFO xuất hiện ở phía trên
        super().__init__(game, x, y, image_path, scale=(45, 45))
        self.speed = random.randint(2, 5)
        self.direction = 1  # Ban đầu di chuyển sang phải
        self.bullets = []
        self.bullet_image = bullet_image
        self.shoot_delay = random.randint(1000, 3000)               # Thời gian giữa các lần bắn (ms)
        self.last_shot_time = pygame.time.get_ticks()               # Lần bắn cuối cùng
        self.behavior = random.choice(["aggressive", "passive"])    # Hành vi ngẫu nhiên

    def move_left_right(self):
        """Di chuyển UFO qua lại trên màn hình."""
        if not self.exploding:
            self.x += self.speed * self.direction
            if self.x <= 0 or self.x >= DISPLAY_WIDTH - self.width:
                self.direction *= -1                                # Đổi hướng khi chạm biên

    def shoot(self, target):
        """UFO bắn đạn theo hướng máy bay người chơi."""
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot_time > self.shoot_delay:
            # Tính hướng bắn theo vector hướng tới mục tiêu
            if target:
                dx = target.x + target.width // 2 - (self.x + self.width // 2)
                dy = target.y + target.height // 2 - (self.y + self.height)
                magnitude = (dx**2 + dy**2)**0.5                    # Tính độ dài vector
                dx, dy = dx / magnitude, dy / magnitude             # Chuẩn hóa vector

                bullet = Bullet(self.game, self.x + self.width // 2, self.y + self.height, self.bullet_image, dx, dy, 5)
                self.bullets.append(bullet)
                self.last_shot_time = current_time

    def evade_bullets(self, bullets):
        for bullet in bullets:
            if abs(self.x - bullet.x) < 50 and abs(self.y - bullet.y) < 100:        # Nếu đạn gần UFO
                self.x += self.speed * (-1 if bullet.x > self.x else 1)             # Né đạn sang bên ngược lại
                break

    def update(self, players):
        """Cập nhật hành động của UFO."""
        if not players:         # Kiểm tra nếu danh sách người chơi rỗng
            return              # Không thực hiện gì nếu không còn người chơi
        self.move_left_right()
        target_player = random.choice(players)                      # Chọn ngẫu nhiên 1 người chơi để bắn
        if self.behavior == "aggressive" or random.random() < 0.5:  # Bắn thường xuyên hơn nếu đạt trạng thái "aggressive"
            self.shoot(target_player)

        self.evade_bullets([b for p in players for b in p.bullets])

        for bullet in self.bullets[:]:
            if bullet.move():
                bullet.draw()
            else:
                self.bullets.remove(bullet)

        self.draw()