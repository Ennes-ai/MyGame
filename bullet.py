import pygame
import settings
import sys
import random
import enemy

class Bullet():
    def __init__(self, x, y, direction = 1):
        self.x = x
        self.y = y
        self.width = 10
        self.height = 5
        self.speed = settings.BULLET_SPEED
        self.direction = direction  # 1 for right, -1 for left
        self.color = settings.BLACK

    def update(self, dt):
        self.x += self.speed * self.direction * dt

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height),border_top_right_radius=5, border_bottom_right_radius=5)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)