import pygame
from os import path
import sys

# Get the script directory 
script_dir = path.dirname(path.abspath(__file__))
dragon_dir = path.join(script_dir, "dragon")
attacks_dir = path.join(script_dir, "attacks")
defense_dir = path.join(script_dir, "defense")
attackanimation_dir = path.join(script_dir, "attackanimation")

# Initialising pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 650

# Defining screen colours
WHITE = (255, 255, 255)
GREY = (71, 79, 86) 

# Game variables
FPS = 60

# Displaying the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Setting a caption
pygame.display.set_caption("Dragon Battle Game")

# Setting the clock
clock = pygame.time.Clock()

# Fill screen
def draw_background():
    screen.fill(GREY)

# Draw lines
def draw_lines():
    #middle line
    pygame.draw.line(screen, WHITE, (SCREEN_WIDTH//2, 0), (SCREEN_WIDTH//2, SCREEN_HEIGHT), 3)
    #bottom line
    pygame.draw.line(screen, WHITE, (0, SCREEN_HEIGHT - 100), (SCREEN_WIDTH, SCREEN_HEIGHT - 100), 3)
    #lines to the left and right
    pygame.draw.line(screen, WHITE, (120, 0), (120, SCREEN_HEIGHT - 100), 3)
    pygame.draw.line(screen, WHITE, (880, 0), (880, SCREEN_HEIGHT - 100), 3)

# Load dragons
dragon1_img = pygame.image.load(path.join(dragon_dir, "dragon1.png")).convert_alpha()
dragon1_img = pygame.transform.scale(dragon1_img, (150, 150))
#Load dragons
dragon2_img = pygame.image.load(path.join(dragon_dir, "dragon2flip.png")).convert_alpha()
dragon2_img = pygame.transform.scale(dragon2_img, (150, 150))

# Load attacks
attack6_img = pygame.image.load(path.join(attacks_dir, "attack6.png")).convert_alpha()
attack7_img = pygame.image.load(path.join(attacks_dir, "attack7.png")).convert_alpha()
attack8_img = pygame.image.load(path.join(attacks_dir, "attack8.png")).convert_alpha()
attack1_img = pygame.image.load(path.join(attacks_dir, "attack1.png")).convert_alpha()
attack2_img = pygame.image.load(path.join(attacks_dir, "attack2.png")).convert_alpha()
attack3_img = pygame.image.load(path.join(attacks_dir, "attack3.png")).convert_alpha()

# Load defense
defense1_img = pygame.image.load(path.join(defense_dir, "defense1.png")).convert_alpha()
defense10_img = pygame.image.load(path.join(defense_dir, "defense10.png")).convert_alpha()
defense3_img = pygame.image.load(path.join(defense_dir, "defense3.png")).convert_alpha()
defense12_img = pygame.image.load(path.join(defense_dir, "defense12.png")).convert_alpha()
defense6_img = pygame.image.load(path.join(defense_dir, "defense6.png")).convert_alpha()
defense8_img = pygame.image.load(path.join(defense_dir, "defense8.png")).convert_alpha()

#Load attack animation and resize it
attack_animation_img = pygame.image.load(path.join(attackanimation_dir, "attackanimation1.png")).convert_alpha()
attack_animation_img = pygame.transform.scale(attack_animation_img, (80, 50))

# Create sprite group 
all_sprites = pygame.sprite.Group()
player_fireballs = pygame.sprite.Group()
enemy_fireballs = pygame.sprite.Group()

# Defining Font Variables
text_font = pygame.font.SysFont("Arial", 30, bold=True, italic=True)
health_font = pygame.font.SysFont("Arial", 18, bold=True)
small_font = pygame.font.SysFont("Arial", 16, bold=True)  

# Draw text
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# Defining class Player
class Player(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 5
        self.moving = False

        # Health bar
        self.health_max = 100
        self.health_current = 100
        self.health_target = 100
        self.health_bar_length = 300
        self.health_per_pixel = self.health_max / self.health_bar_length
        self.health_change_speed = 1

#movement keys for players
    def move(self, keys):
        self.moving = False
        if keys[pygame.K_UP]:
            self.rect.y = self.rect.y - self.speed
            self.moving = True
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
            self.moving = True
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
            self.moving = True
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            self.moving = True
#keeping the player within their area of the screen
        if self.rect.left < SCREEN_WIDTH//2:
            self.rect.left = SCREEN_WIDTH//2
        if self.rect.right > 880:
            self.rect.right = 880
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT - 100:
            self.rect.bottom = SCREEN_HEIGHT - 100

    #Updating the health bar
    def update(self):
        self.update_health_bar()

    #Method for lose_health
    def lose_health(self, amount):
        if not self.moving:
            if self.health_target > 0:
                self.health_target -= amount
            if self.health_target < 0:
                self.health_target = 0

    #Method for gain_health
    def gain_health(self, amount):
        if self.health_target < self.health_max:
            self.health_target += amount
        if self.health_target > self.health_max:
            self.health_target = self.health_max

    #Method for update_health_bar
    def update_health_bar(self):
        transition_width = 0
        transition_color = (255,0,0)

#Increase the health to the target health
        if self.health_current < self.health_target:
            self.health_current += self.health_change_speed
            transition_width = int((self.health_target - self.health_current) / self.health_per_pixel)
            transition_color = (0,255,0)

#Decrease the health to the target health
        if self.health_current > self.health_target:
            self.health_current -= self.health_change_speed
            transition_width = int((self.health_target - self.health_current) / self.health_per_pixel)
            transition_color = (255,255,0)

#Make health bar move its parts
        bar_width = int(self.health_current / self.health_per_pixel)
        health_bar = pygame.Rect(628, 560, bar_width, 25)
        transition_bar = pygame.Rect(health_bar.right, 560, transition_width, 25)

#drawing health bars on to the screen
        pygame.draw.rect(screen, (255,0,0), health_bar)
        pygame.draw.rect(screen, transition_color, transition_bar)
        pygame.draw.rect(screen, (255,255,255), (628, 560, self.health_bar_length, 25), 4)

#showing current health
        player_health_text = health_font.render(str(int(self.health_current)) + "/" + str(self.health_max), True, WHITE)
        screen.blit(player_health_text, (628 + self.health_bar_length // 2 - player_health_text.get_width() // 2, 560))

    # Shoot method
    def shoot(self):
        fireball = bullet(self.rect.left, self.rect.centery, "left")
        all_sprites.add(fireball)
        player_fireballs.add(fireball)
        if self.health_current > 0:
            fireball = bullet(self.rect.left, self.rect.centery, "left")
            all_sprites.add(fireball)
            player_fireballs.add(fireball)
        else:
            draw_text("Cannot attack, you are defeated!", text_font, WHITE, SCREEN_WIDTH//2 - 200, 20)


#class for attack with methods and attributes passed to it
class Attack(pygame.sprite.Sprite):
    def __init__(self, image, x, y, key_hint):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.key_hint = key_hint
# Draw the object and display its key near it, adjusting position based on which side of the screen it's on
    def draw(self):
        screen.blit(self.image, self.rect)
        hint_text = small_font.render(self.key_hint, True, WHITE)
        if self.rect.centerx > SCREEN_WIDTH // 2:
            screen.blit(hint_text, (self.rect.left + 5, self.rect.bottom - hint_text.get_height() - 5))
        else:
            screen.blit(hint_text, (self.rect.right - hint_text.get_width() - 5, self.rect.bottom - hint_text.get_height() - 5))

#class for defense with methods and attributes passed to it
class Defense(pygame.sprite.Sprite):
    def __init__(self, image, x, y, key_hint):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.key_hint = key_hint

#draw objects and display the key near it and adjust position based on the side of the screen
    def draw(self):
        screen.blit(self.image, self.rect)
        hint_text = small_font.render(self.key_hint, True, WHITE)
        if self.rect.centerx > SCREEN_WIDTH // 2:
            screen.blit(hint_text, (self.rect.left + 5, self.rect.bottom - hint_text.get_height() - 5))
        else:
            screen.blit(hint_text, (self.rect.right - hint_text.get_width() - 5, self.rect.bottom - hint_text.get_height() - 5))

# Enemy class
class Enemy(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 5
        self.moving = False

        # Health
        self.health_max = 100
        self.health_current = 100
        self.health_target = 100
        self.health_bar_length = 300
        self.health_per_pixel = self.health_max / self.health_bar_length
        self.health_change_speed = 1

#Moving for enemy
    def move(self, keys):
        self.moving = False
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
            self.moving = True
        if keys[pygame.K_s]:
            self.rect.y += self.speed
            self.moving = True
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
            self.moving = True
        if keys[pygame.K_d]:
            self.rect.x += self.speed
            self.moving = True

        if self.rect.left < 120:
            self.rect.left = 120
        if self.rect.right > SCREEN_WIDTH//2:
            self.rect.right = SCREEN_WIDTH//2
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT - 100:
            self.rect.bottom = SCREEN_HEIGHT - 100

    def update(self):
        self.update_health_bar()

    def lose_health(self, amount):
        if not self.moving:
            if self.health_target > 0:
                self.health_target -= amount
            if self.health_target < 0:
                self.health_target = 0

    def gain_health(self, amount):
        if self.health_target < self.health_max:
            self.health_target += amount
        if self.health_target > self.health_max:
            self.health_target = self.health_max

    def update_health_bar(self):
        transition_width = 0
        transition_color = (255,0,0)

        if self.health_current < self.health_target:
            self.health_current += self.health_change_speed
            transition_width = int((self.health_target - self.health_current) / self.health_per_pixel)
            transition_color = (0,255,0)

        if self.health_current > self.health_target:
            self.health_current -= self.health_change_speed
            transition_width = int((self.health_target - self.health_current) / self.health_per_pixel)
            transition_color = (255,255,0)

        bar_width = int(self.health_current / self.health_per_pixel)
        health_bar = pygame.Rect(130, 560, bar_width, 25)
        transition_bar = pygame.Rect(health_bar.right, 560, transition_width, 25)

        pygame.draw.rect(screen, (255,0,0), health_bar)
        pygame.draw.rect(screen, transition_color, transition_bar)
        pygame.draw.rect(screen, (255,255,255), (130, 560, self.health_bar_length, 25), 4)

        health_text = health_font.render(str(int(self.health_current)) + "/" + str(self.health_max), True, WHITE)
        screen.blit(health_text, (130 + self.health_bar_length // 2 - health_text.get_width() // 2, 560))

    # Shoot method
    def shoot(self):
        fireball = bullet(self.rect.right, self.rect.centery, "right")
        all_sprites.add(fireball)
        enemy_fireballs.add(fireball)
        if self.health_current > 0:
            fireball = bullet(self.rect.right, self.rect.centery, "right")
            all_sprites.add(fireball)
            enemy_fireballs.add(fireball)
        else:
            draw_text("Cannot attack, you are defeated!", text_font, WHITE, SCREEN_WIDTH//2 - 200, 20)

#class for bullets
class bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction):
        pygame.sprite.Sprite.__init__(self)
        self.image = attack_animation_img
        self.rect = self.image.get_rect()
        self.rect.centery = y
        self.direction = direction

# Set bullet starting position and speed based on direction
        if direction == "left":
            self.rect.right = x
            self.speedx = -10
        else:
            self.rect.left = x
            self.speedx = 10

    def update(self):
        self.rect.x += self.speedx
# Remove the bullet if it moves off-screen
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()

# Track if attacks are currently active
player_attacking = False
enemy_attacking = False

# Create player and enemy
player = Player(dragon2_img, SCREEN_WIDTH - 200, SCREEN_HEIGHT // 2)
enemy = Enemy(dragon1_img, 200, SCREEN_HEIGHT // 2)

# Create attacks with key hints
attack1 = Attack(pygame.transform.scale(attack6_img, (130, 90)), SCREEN_WIDTH - 50, 45, "press Q")
attack2 = Attack(pygame.transform.scale(attack7_img, (130, 90)), SCREEN_WIDTH - 50, 135, "press A")
attack3 = Attack(pygame.transform.scale(attack8_img, (130, 90)), SCREEN_WIDTH - 50, 225, "press Z")
attack1_enemy = Attack(pygame.transform.scale(attack1_img, (130, 90)), 50, 45, "press P")
attack2_enemy = Attack(pygame.transform.scale(attack2_img, (130, 90)), 50, 135, "press L")
attack3_enemy = Attack(pygame.transform.scale(attack3_img, (130, 90)), 50, 225, "press M")
all_sprites.add(attack1, attack2, attack3, attack1_enemy, attack2_enemy, attack3_enemy)

# Create defenses with key hints
defense1 = Defense(pygame.transform.scale(defense1_img, (130, 90)), SCREEN_WIDTH - 50, 315, "press W")
defense2 = Defense(pygame.transform.scale(defense10_img, (130, 90)), SCREEN_WIDTH - 50, 405, "press S")
defense3 = Defense(pygame.transform.scale(defense3_img, (130, 90)), SCREEN_WIDTH - 50, 495, "press X")
defense1_enemy = Defense(pygame.transform.scale(defense12_img, (130, 90)), 50, 315, "press O")
defense2_enemy = Defense(pygame.transform.scale(defense6_img, (130, 90)), 50, 405, "press K")
defense3_enemy = Defense(pygame.transform.scale(defense8_img, (130, 90)), 50, 495, "press N")
all_sprites.add(defense1, defense2, defense3, defense1_enemy, defense2_enemy, defense3_enemy)

# Add player and enemy to sprites
all_sprites.add(player)
all_sprites.add(enemy)

# Game over function
def game_over(winner):
    font_big = pygame.font.SysFont("Arial", 60, bold=True)
    font_small = pygame.font.SysFont("Arial", 40, bold=True)

    if winner == "player":
        game_over_text = font_big.render("YOU WIN!", True, WHITE)
    elif winner == "enemy":
        game_over_text = font_big.render("YOU LOSE!", True, WHITE)
    else:
        game_over_text = font_big.render("GAME OVER!", True, WHITE)

    # Draw background
    screen.fill(GREY)

    # Draw game over text
    screen.blit(game_over_text, (SCREEN_WIDTH//2 - game_over_text.get_width()//2, SCREEN_HEIGHT//2 - game_over_text.get_height()//2))

    # Show final health
    player_health_text = font_small.render(f"Player Health: {int(player.health_current)}/{player.health_max}", True, WHITE)
    enemy_health_text = font_small.render(f"Enemy Health: {int(enemy.health_current)}/{enemy.health_max}", True, WHITE)

    screen.blit(player_health_text, (SCREEN_WIDTH//2 - player_health_text.get_width()//2,SCREEN_HEIGHT//2 + game_over_text.get_height()))
    screen.blit(enemy_health_text, (SCREEN_WIDTH//2 - enemy_health_text.get_width()//2,SCREEN_HEIGHT//2 + game_over_text.get_height() + 50))

    pygame.display.update()
    pygame.time.delay(5000)
    pygame.quit()
    sys.exit()

    # Game loop
run = True
while run:
    clock.tick(FPS)
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.KEYDOWN:
            # Player attacks
            if event.key in [pygame.K_q, pygame.K_a, pygame.K_z]:
                player.shoot()
                player_attacking = True

            # Player defense
            if event.key == pygame.K_w and enemy_attacking:
                player.gain_health(10)
            if event.key == pygame.K_s and enemy_attacking:
                player.gain_health(10)
            if event.key == pygame.K_x and enemy_attacking:
                player.gain_health(20)

            # Enemy attacks
            if event.key in [pygame.K_p, pygame.K_l, pygame.K_m]:
                enemy.shoot()
                enemy_attacking = True

            # Enemy defense
            if event.key == pygame.K_o and player_attacking:
                enemy.gain_health(10)
            if event.key == pygame.K_k and player_attacking:
                enemy.gain_health(15)
            if event.key == pygame.K_n and player_attacking:
                enemy.gain_health(20)

    # Update player and enemy movement
    player.move(keys)
    enemy.move(keys)

    # Update all sprites
    all_sprites.update()

    # Player bullets hit enemy
    hits = pygame.sprite.groupcollide(player_fireballs, pygame.sprite.Group(enemy), True, False)
    for hit in hits:
        enemy.lose_health(10)
        player_attacking = False

    # Enemy bullets hit player
    hits = pygame.sprite.groupcollide(enemy_fireballs, pygame.sprite.Group(player), True, False)
    for hit in hits:
        player.lose_health(10)
        enemy_attacking = False

    # Check for game over
    if player.health_current <= 0:
        game_over("enemy")
    elif enemy.health_current <= 0:
        game_over("player")

    # Draw everything
    draw_background()
    draw_lines()

    for sprite in all_sprites:
        if hasattr(sprite, 'draw'):
            sprite.draw()
        else:
            screen.blit(sprite.image, sprite.rect)

    player.update_health_bar()
    enemy.update_health_bar()

    draw_text("HEALTH", text_font, WHITE, 10, 550)
    draw_text("HEALTH", text_font, WHITE, 508, 550)

    pygame.display.flip()



















