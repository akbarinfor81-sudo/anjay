import pygame
import random

# Inisialisasi Pygame
pygame.init()

# Konstanta
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Setup layar
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Parkour Game")
clock = pygame.time.Clock()

# Kelas Player
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.center = (100, SCREEN_HEIGHT - 100)
        self.vel_y = 0
        self.on_ground = True

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:  # Gerak kiri
            self.rect.x -= 5
        if keys[pygame.K_d]:  # Gerak kanan
            self.rect.x += 5
        if keys[pygame.K_SPACE] and self.on_ground:  # Lompat
            self.vel_y = -15
            self.on_ground = False

        # Gravitasi
        self.vel_y += 1
        self.rect.y += self.vel_y

        # Cek tanah
        if self.rect.bottom >= SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
            self.vel_y = 0
            self.on_ground = True

        # Batas layar
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

# Kelas Obstacle
class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def update(self):
        self.rect.x -= 5  # Gerak kiri
        if self.rect.right < 0:
            self.kill()  # Hapus jika keluar layar

# Grup sprite
all_sprites = pygame.sprite.Group()
obstacles = pygame.sprite.Group()
player = Player()
all_sprites.add(player)

# Loop utama
running = True
score = 0
font = pygame.font.SysFont(None, 36)

while running:
    clock.tick(FPS)
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Tambah obstacle secara acak
    if random.randint(1, 100) == 1:
        obs = Obstacle(SCREEN_WIDTH, SCREEN_HEIGHT - 100)
        all_sprites.add(obs)
        obstacles.add(obs)

    # Update semua sprite
    all_sprites.update()

    # Cek tabrakan
    if pygame.sprite.spritecollide(player, obstacles, False):
        running = False  # Game over

    # Gambar semua
    all_sprites.draw(screen)

    # Tampilkan skor
    score += 1
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
