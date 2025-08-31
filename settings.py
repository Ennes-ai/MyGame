import pygame

GENİSLİK = 1280
YÜKSEKLİK = 720

FPS = 60

PLAYER_HİGH_SPEED = 160
PLAYER_SPEED = 144
PLAYER_JUMP_HEIGHT = -400
PLAYER_HEALTH = 100
PLAYER_KNOCKBACK = 300
PLAYER_KNOCKBACK_DURATION = 200  # ms
PLAYER_KNOCKBACK_VELOCITY = 200  # px/s


ENEMY_HEALTH = 100
ENEMY2_HEALTH = 150
ENEMY3_HEALTH = 250
ENEMY_SPEED = 120
ENEMY2_SPEED = 150
ENEMY3_SPEED = 100
ENEMY_KNOCKBACK_DISTANCE = 200
ENEMY_KNOCKBACK_DURATION = 200  # ms



BULLET_SPEED = 700

GRAVİTY = 1000
VELOCİTY_Y = 0

# Renkler
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

YER_SEVİYESİ = YÜKSEKLİK - 60

BACKGROUND = "graphics/background.jpg"

#sound
BULLET_SOUND ="sound/bullet-sound.mp3"
ENEMY_DEAD_SOUND  = "sound/enemy-dead-sound.mp3"
HİT_SOUND ="sound/hit-sound.mp3"
axe_sound = "sound/axe_sound.mp3"

# Animation
ıdle_sheet = "graphics/ıdle/Warrior 1 - Axe - Idle.png"
Attack = "graphics/attack/Warrior 1 - Axe - Attack 1.png"
walk = "graphics/walk/Warrior 1 - Axe - Walk.png"
jump = "graphics/jump/Warrior 1 - Axe - Jump.png"