import pygame
import settings
import sys
import random

class Enemy():
    def __init__(self, x, y):
        self.width = 50
        self.height = 70
        self.x = x
        self.y = y
        self.vel_y = 0
        self.health = settings.ENEMY_HEALTH
        self.on_ground = False
        self.speed = settings.ENEMY_SPEED
        self.color = settings.RED
        self.knockback_duration = 0
        self.knockback = 0
        
        if self.knockback_duration  !=0:
            self.knockback_start_time = pygame.time.get_ticks()
            self.knockback_distance = settings.ENEMY_KNOCKBACK_DISTANCE
            if self.knockback_duration > 0:
                self.x += self.knockback_distance * (settings.FPS/ 1000)  # px/s to px/frame
            else:
                self.x -= self.knockback_distance * (settings.FPS/ 1000)
    def update(self,dt):
        self.vel_y += settings.GRAVİTY * dt
        self.y += self.vel_y * dt # Convert dt to seconds

        self.x += self.speed * dt
        if self.x <= 0 or self.x + self.width >= settings.GENİSLİK:
            self.speed *= -1  # Yön değiştir


        # Zemin kontrolü
        if self.y + self.height >= settings.YER_SEVİYESİ:
            self.y = settings.YER_SEVİYESİ - self.height
            self.vel_y = 0
            self.on_ground = True
        
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height) )

    def take_damage(self, amount):
        self.health -= amount
        

    def die(self):
        print("Enemy died")
        # Play death sound or trigger death animation here

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    # def knockback(self, direction,dt):
    #     if direction == "left":
    #         self.knockback_distance = -settings.ENEMY_KNOCKBACK_DISTANCE
    #     elif direction == "right":
    #         self.knockback_distance = settings.ENEMY_KNOCKBACK_DISTANCE