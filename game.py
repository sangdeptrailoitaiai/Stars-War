import pygame, random, sys, os
from gameobject import *
from meteor import *
from starship import *
from ufo import *
from boss import *
from background import *
from parameters import *

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()  
        self.menu_music = os.path.join(SCRIPT_DIR, "image/Sound/menusound.mp3")
        self.click_sound = os.path.join(SCRIPT_DIR, "image/Sound/mouseclicksound.mp3")
        self.display_surface = pygame.display.set_mode((DISPLAY_WIDTH, DISPLAY_HEIGHT))
        pygame.display.set_caption("STARS WAR")
        self.clock = pygame.time.Clock()
        self.background = Background()
        self.players = []
        self.meteors = [Meteor(self, f"image/Meteors/meteor{random.choice([1,3,4,2])}.png") for _ in range(5)]
        self.ufos = [UFO(self, f'image/UFO/ufo{random.choice([1, 10, 6, 3, 9, 7, 2, 4, 5, 8])}.png', 'image/bulletboss3.png') for _ in range(3)] 
        self.difficulty = "Medium"
        self.scores = [0, 0]
        self.boss = None  
        self.running = True
        self.player_names = ["Player 1", "Player 2"]

    def draw_scores(self):
        """Hiển thị điểm của người chơi trên màn hình."""
        font = pygame.font.Font(FONT_PATH, 32)
        if len(self.players) == 1:
            score_text = font.render(f"{self.player_names[0]}: {self.scores[0]}", True, WHITE)
            self.display_surface.blit(score_text, (10, 10))
        elif len(self.players) == 2:
            score_text1 = font.render(f"{self.player_names[0]}: {self.scores[0]}", True, WHITE)
            score_text2 = font.render(f"{self.player_names[1]}: {self.scores[1]}", True, WHITE)
            self.display_surface.blit(score_text1, (10, 10))
            self.display_surface.blit(score_text2, (10, 50))

    def play_game_music(self):
        """Phát nhạc nền cho game"""
        pygame.mixer.music.load(os.path.join(SCRIPT_DIR, 'image/Sound/SoundGame.mp3'))
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
    
    def play_menu_music(self):
        """Phát nhạc nền menu"""
        pygame.mixer.music.load(self.menu_music)
        pygame.mixer.music.set_volume(0.5) 
        pygame.mixer.music.play(-1) 

    def stop_menu_music(self):
        """Dừng nhạc"""
        pygame.mixer.music.stop()

    def victory_music(self):
        """Victory Music"""
        pygame.mixer.music.load(os.path.join(SCRIPT_DIR, 'image/Sound/victorysound.mp3'))
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(fade_ms = 4000)

    def mission_failed_music(self):
        """Mission Failed Music"""
        pygame.mixer.music.load(os.path.join(SCRIPT_DIR, 'image/Sound/missionfailed.mp3'))
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)

    def play_click_sound(self):
        """Phát âm thanh click chuột"""
        click_sound = pygame.mixer.Sound(self.click_sound)
        click_sound.set_volume(1.0) 
        click_sound.play()

    def draw_button(self, text, rect, mouse_pos, mouse_click, action=None):
        """Vẽ nút bấm với hiệu ứng hover."""
        pygame.font.init()
        font = pygame.font.Font(FONT_PATH, 26)
        button_color = (200, 0, 0) if rect.collidepoint(mouse_pos) else (100, 0, 0)
        if not self.display_surface:
            raise ValueError("Display surface is not initialized or has been closed.")
        pygame.draw.rect(self.display_surface, button_color, rect, border_radius=10)
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect(center = rect.center)
        self.display_surface.blit(text_surface, text_rect)
        if rect.collidepoint(mouse_pos) and mouse_click and action:
            self.play_click_sound() 
            action()

    def main_menu(self):
        """Hiển thị menu chính."""
        self.play_menu_music()
        menu_bg = pygame.transform.scale(MENU_BG_IMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
        menu_running = True
        while menu_running:
            mouse_pos = pygame.mouse.get_pos()
            mouse_click = pygame.mouse.get_pressed()[0]

            self.display_surface.blit(menu_bg, (0, 0))
            title_font = pygame.font.Font(FONT_PATH, 79)
            title_text = title_font.render("STARS WAR", True, WHITE)
            title_rect = title_text.get_rect(center=(DISPLAY_WIDTH // 2, 100))
            self.display_surface.blit(title_text, title_rect)

            # Buttons
            one_player_btn = pygame.Rect(410, 250, 200, 50)
            two_player_btn = pygame.Rect(410, 350, 200, 50)
            exit_btn = pygame.Rect(410, 450, 200, 50)
            self.draw_button("1 PLAYER", one_player_btn, mouse_pos, mouse_click, lambda: self.enter_player_names(1))
            self.draw_button("2 PLAYERS", two_player_btn, mouse_pos, mouse_click, lambda: self.enter_player_names(2))
            self.draw_button("EXIT", exit_btn, mouse_pos, mouse_click, self.exit_game)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    menu_running = False
                    self.running = False
                    pygame.quit()
                    sys.exit()  

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

    def enter_player_names(self, players):
        """Nhập tên người chơi."""
        name_running = True
        input_boxes = [pygame.Rect(410, 250 + i * 100, 200, 50) for i in range(players)]
        player_names = [""] * players
        active_box = 0
        name_bg = pygame.transform.scale(MENU_BG_IMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))

        while name_running:
            mouse_pos = pygame.mouse.get_pos()
            mouse_click = pygame.mouse.get_pressed()[0]

            self.display_surface.blit(name_bg, (0, 0))  # Add background
            font = pygame.font.Font(FONT_PATH, 32)
            title_text = font.render("ENTER PLAYER NAME", True, WHITE)
            title_rect = title_text.get_rect(center=(DISPLAY_WIDTH // 2, 100))
            self.display_surface.blit(title_text, title_rect)

            for i, box in enumerate(input_boxes):
                pygame.draw.rect(self.display_surface, (255, 255, 255), box, 2)
                name_text = font.render(player_names[i], True, WHITE)
                self.display_surface.blit(name_text, (box.x + 5, box.y + 5))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    name_running = False
                    self.running = False
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for i, box in enumerate(input_boxes):
                        if box.collidepoint(event.pos):
                            active_box = i
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if all(player_names):
                            self.player_names[:players] = player_names
                            self.select_difficulty(players)
                            return
                    elif event.key == pygame.K_BACKSPACE:
                        player_names[active_box] = player_names[active_box][:-1]
                    else:
                        player_names[active_box] += event.unicode

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

    def select_difficulty(self, players):
        """Hiển thị màn hình chọn độ khó."""
        self.play_menu_music()  
        menu_bg = pygame.transform.scale(MENU_BG_IMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
        difficulty_running = True
        while difficulty_running:
            mouse_pos = pygame.mouse.get_pos()
            mouse_click = pygame.mouse.get_pressed()[0]

            self.display_surface.blit(menu_bg, (0, 0))
            title_font = pygame.font.Font(FONT_PATH, 56)
            title_text = title_font.render("SELECT DIFFICULTY", True, WHITE)
            title_rect = title_text.get_rect(center=(DISPLAY_WIDTH // 2, 100))
            self.display_surface.blit(title_text, title_rect)

            # Buttons
            easy_btn = pygame.Rect(410, 200, 200, 50)
            medium_btn = pygame.Rect(410, 300, 200, 50)
            hard_btn = pygame.Rect(410, 400, 200, 50)
            back_btn = pygame.Rect(410, 500, 200, 50)
            self.draw_button("EASY", easy_btn, mouse_pos, mouse_click, lambda: self.start_game(players, "Easy"))
            self.draw_button("MEDIUM", medium_btn, mouse_pos, mouse_click, lambda: self.start_game(players, "Medium"))
            self.draw_button("HARD", hard_btn, mouse_pos, mouse_click, lambda: self.start_game(players, "Hard"))
            self.draw_button("BACK", back_btn, mouse_pos, mouse_click, self.main_menu)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    difficulty_running = False
                    self.running = False
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

    def start_game(self, players, difficulty):
        """Khởi động trò chơi."""
        self.stop_menu_music()
        self.players = [
            Starship(self, 100, DISPLAY_HEIGHT - 120, 'image/ship2.png',
                     {'up': pygame.K_w, 'down': pygame.K_s, 'left': pygame.K_a, 'right': pygame.K_d, 'shoot': pygame.K_b},
                     BULLET1_IMG)
        ]
        if players == 2:
            self.players.append(
                Starship(self, DISPLAY_WIDTH - 200, DISPLAY_HEIGHT - 120, 'image/ship1.png',
                         {'up': pygame.K_UP, 'down': pygame.K_DOWN, 'left': pygame.K_LEFT, 'right': pygame.K_RIGHT, 'shoot': pygame.K_k},
                         BULLET3_IMG)
            )
        self.difficulty = difficulty
        if difficulty == "Medium":
            self.ufos = [UFO(self, f'image/UFO/ufo{random.choice([1, 10, 6, 3, 9, 7, 2, 4, 5, 8])}.png', 'image/bulletboss3.png') for _ in range(5)]
        elif difficulty == "Hard":
            self.ufos = [UFO(self, f'image/UFO/ufo{random.choice([1, 10, 6, 3, 9, 7, 2, 4, 5, 8])}.png', 'image/bulletboss3.png') for _ in range(7)]
        else:
            self.ufos = [UFO(self, f'image/UFO/ufo{random.choice([1, 10, 6, 3, 9, 7, 2, 4, 5, 8])}.png', 'image/bulletboss3.png') for _ in range(3)]
        self.running = True
        self.play()

    def exit_game(self):
        self.stop_menu_music()  
        pygame.quit()
        sys.exit()
    
    def _pause(self):
        paused = True
        while paused:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        paused = False
                        break

    def draw_player_names(self):
        """Hiển thị tên người chơi dưới tàu vũ trụ."""
        font = pygame.font.Font(FONT_PATH, 24)
        for player, name in zip(self.players, self.player_names):
            name_text = font.render(name, True, WHITE)
            name_rect = name_text.get_rect(center=(player.rect().centerx, player.rect().bottom + 20))
            self.display_surface.blit(name_text, name_rect)

    def play(self):
        """Chạy trò chơi."""
        self.play_game_music() 
        while self.running:
            keys = pygame.key.get_pressed()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                            self._pause()
                    for player in self.players:
                        if event.key == player.controls['shoot']:
                            player.shoot()

            self.background.move()
            self.background.draw(self.display_surface)

            # Điều kiện Boss xuất hiện
            if sum(self.scores) >= 500 and not self.boss:
                 self.boss = Boss(self)


            if self.boss:
                self.boss.update(self.players)      # Truyền danh sách người chơi để Boss nhắm mục tiêu
                # Va chạm giữa đạn người chơi và Boss
                for player in self.players:
                    for bullet in player.bullets[:]:
                        if bullet.rect().colliderect(self.boss.rect()):
                            BOOM_SOUND.play()       # Play Boom sound
                            self.boss.health -= 20
                            player.bullets.remove(bullet)
                            if self.boss.health <= 0:
                                if not self.boss.draw_explosion():
                                    self.stop_menu_music()
                                    self.victory_music()
                                    self.display_message("VICTORY")
                                    self.running = False
                                    self.boss = None  # Loại bỏ boss sau khi tiêu diệt
                                    return
                                    
            # Cập nhật và vẽ meteors
            for meteor in self.meteors:
                meteor.move_down()
                if not meteor.draw():
                    BOOM_SOUND.set_volume(0.6)
                    BOOM_SOUND.play()  # Play Boom sound
                    self.meteors.remove(meteor)

            # Giữ số lượng Meteors
            while len(self.meteors) < 5:
                new_meteor = Meteor(self, f"image/Meteors/meteor{random.choice([1,3,4,2])}.png")
                self.meteors.append(new_meteor)

            # Kiểm tra nếu tất cả người chơi đã bị tiêu diệt
            if not self.players:
                self.running = False
                self.display_message("MISSION FAILED!")
                return

            for player_idx,player in enumerate(self.players):
                player.move(keys)
                if keys[player.controls['shoot']]:              # Kiểm tra phím bắn
                    if not hasattr(self, 'laser_played') or not self.laser_played:
                        LAZER_SOUND.play()
                        self.laser_played = True                # Đánh dấu là âm thanh đã được phát
                else:
                    self.laser_played = False                   # Đặt lại khi không nhấn phím bắn

                if not player.draw():
                    self.players.remove(player)
                    if len(self.players) == 0:
                        self.stop_menu_music()
                        self.mission_failed_music()
                        self.display_message("MISSION FAILED!")
                        self.running = False

                # Tính điểm khi diễn ra va chạm giữa đạn người chơi với các Meteors
                for bullet in player.bullets[:]:
                    if bullet.move():
                        bullet.draw()
                        for meteor in self.meteors[:]:
                            if bullet.rect().colliderect(meteor.rect()):
                                self.scores[player_idx] += 10  # Cộng 10 điểm
                                meteor.exploding = True
                                player.bullets.remove(bullet)
                                break

                        # Tính điểm khi diễn ra va chạm giữa đạn người chơi và UFO
                        for ufo in self.ufos[:]:
                            if bullet.rect().colliderect(ufo.rect()):
                                self.scores[player_idx] += 20  # Cộng 20 điểm
                                ufo.exploding = True
                                player.bullets.remove(bullet)
                                break
                    else:
                        player.bullets.remove(bullet)
                    
                # Kiểm tra va chạm giữa UFO và người chơi (Có hiệu ứng âm thanh)
                for ufo in self.ufos:
                    if player.rect().colliderect(ufo.rect()):
                        BOOM_SOUND.play()  # Play Boom sound
                        player.exploding = True
                        ufo.exploding = True

                # Kiểm tra va chạm giữa các Meteors và người chơi (Có hiệu ứng âm thanh)
                for meteor in self.meteors:
                    if player.rect().colliderect(meteor.rect()):
                        BOOM_SOUND.play()  # Play Boom sound
                        player.exploding = True
                        meteor.exploding = True

            # Cập nhật và vẽ UFOs
            for ufo in self.ufos[:]:
                ufo.update(self.players)
                if ufo.exploding and not ufo.draw():
                    self.ufos.remove(ufo)  # Xóa UFO khi nó bị tiêu diệt    

            # Kiểm tra và tái tạo UFO mới
            target_ufo_count = 3
            if self.difficulty == "Medium":
                target_ufo_count = 5
            elif self.difficulty == "Hard":
                target_ufo_count = 7
            while len(self.ufos) < target_ufo_count:
                new_ufo = UFO(self, f'image/UFO/ufo{random.randint(1, 10)}.png', 'image/bulletboss3.png')
                self.ufos.append(new_ufo)

            for ufo in self.ufos[:]:
                ufo.update(self.players)  # Truyền danh sách người chơi để UFO nhắm mục tiêu
                # Kiểm tra va chạm giữa đạn UFO và người chơi (Có hiệu ứng âm thanh)
                for bullet in ufo.bullets[:]:
                    for player in self.players[:]:
                        if player.rect().colliderect(bullet.rect()):
                            BOOM_SOUND.play()  # Play Boom sound
                            player.exploding = True
                            ufo.bullets.remove(bullet)
                            break

                # Va chạm giữa UFO và đạn của người chơi (Có hiệu ứng âm thanh)
                for player in self.players:
                    for bullet in player.bullets[:]:
                        if bullet.rect().colliderect(ufo.rect()):
                            BOOM_SOUND.play()  # Play Boom sound
                            ufo.exploding = True
                            player.bullets.remove(bullet)
                            break

            # Hiển thị điểm
            self.draw_scores()
            self.draw_player_names()

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

        pygame.quit()
        sys.exit()

    def display_message(self, text):
        font = pygame.font.Font(FONT_PATH, 64)
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect(center=(DISPLAY_WIDTH // 2, DISPLAY_HEIGHT // 2))
        self.display_surface.blit(text_surface, text_rect)
        pygame.display.update()
        pygame.time.wait(3000)
        if text == "VICTORY":
            self.display_victory_message()
        self.display_restart_option()

    def display_victory_message(self):
        """Hiển thị thông điệp chúc mừng chiến thắng."""
        victory_running = True
        victory_bg = pygame.transform.scale(MENU_BG_IMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
        while victory_running:
            mouse_pos = pygame.mouse.get_pos()
            mouse_click = pygame.mouse.get_pressed()[0]

            self.display_surface.blit(victory_bg, (0, 0))
            font = pygame.font.Font(FONT_PATH, 32)
            victory_text = font.render("Congratulations! You won!", True, WHITE)
            victory_rect = victory_text.get_rect(center=(DISPLAY_WIDTH // 2, DISPLAY_HEIGHT // 2 - 50))
            self.display_surface.blit(victory_text, victory_rect)

            # Buttons
            continue_btn = pygame.Rect(410, 300, 200, 50)
            self.draw_button("PLAY AGAIN!", continue_btn, mouse_pos, mouse_click, self.display_restart_option)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    victory_running = False
                    self.running = False
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

    def display_restart_option(self):
        """Hiển thị tùy chọn khởi động lại hoặc thoát."""
        restart_running = True
        restart_bg = pygame.transform.scale(MENU_BG_IMG, (DISPLAY_WIDTH, DISPLAY_HEIGHT))
        while restart_running:
            mouse_pos = pygame.mouse.get_pos()
            mouse_click = pygame.mouse.get_pressed()[0]

            self.display_surface.blit(restart_bg, (0, 0))  # Add background
            font = pygame.font.Font(FONT_PATH, 32)
            restart_text = font.render("Do you want to restart?", True, WHITE)
            restart_rect = restart_text.get_rect(center=(DISPLAY_WIDTH // 2, DISPLAY_HEIGHT // 2 - 50))
            self.display_surface.blit(restart_text, restart_rect)

            # Buttons
            yes_btn = pygame.Rect(410, 300, 200, 50)
            no_btn = pygame.Rect(410, 400, 200, 50)
            self.draw_button("YES", yes_btn, mouse_pos, mouse_click, self.restart_game)
            self.draw_button("NO", no_btn, mouse_pos, mouse_click, self.exit_game)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    restart_running = False
                    self.running = False
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(FRAME_REFRESH_RATE)

    def restart_game(self):
        """Khởi động lại trò chơi."""
        self.__init__()
        self.main_menu()