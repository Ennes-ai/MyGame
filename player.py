import pygame
import settings

class Player:
    def __init__(self, x, y, idle_animation,attack_animation=None,walk_animation=None,jump_animation = None):
        self.width = 70
        self.height = 100
        self.x = x
        self.y = y
        self.vel_y = 0
        self.on_ground = False
        self.speed = settings.PLAYER_SPEED
        self.jump_power = settings.PLAYER_JUMP_HEIGHT
        self.color = (0, 0, 255)
        self.health = settings.PLAYER_HEALTH
        self.attacking = False
        self.attack_cooldown = 500  # ms
        self.last_attack_time = 0
        self.facing_left = False
        self.current_animation = idle_animation
        self.attack_animation = attack_animation
        self.idle_animation = idle_animation
        self.walk_animation = walk_animation
        self.jump_animation = jump_animation
        self.walk = False
        self.knockback= 0
        self.jump = False

    def update(self, keys, dt):
        self.walk = False
        # Yatay hareket
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.walk = True
            self.facing_left = True
            self.current_animation = self.walk_animation 
            if self.x >= 0:
                self.x -= self.speed * dt

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.walk = True
            self.facing_left = False
            self.current_animation = self.walk_animation if self.walk else self.idle_animation
            if self.x + self.width <= settings.GENİSLİK:
                self.x += self.speed * dt

        if (keys[pygame.K_a] or keys[pygame.K_d]) == False:
            self.walk = False
            self.current_animation = self.walk_animation if self.walk else self.idle_animation

        if keys[pygame.K_a] and keys[pygame.K_LSHIFT]:
            if self.x >= 0:
                self.x -= settings.PLAYER_HİGH_SPEED * dt
                if not self.on_ground:
                    self.jump = True

        if keys[pygame.K_d] and keys[pygame.K_LSHIFT]:
            if self.x + self.width <= settings.GENİSLİK:
                self.x += settings.PLAYER_HİGH_SPEED * dt
                if not self.on_ground:
                    self.jump = True

        # Knockback varsa uygula
        if abs(self.knockback) > 1:
            self.x += self.knockback * dt
            if self.knockback > 0:
                self.knockback -= 400 * dt
            else:
                self.knockback += 400 * dt
        else:
            self.knockback = 0
        

        # Zıplama
        if keys[pygame.K_SPACE] and self.on_ground:
            self.jump = True
            self.vel_y = self.jump_power
            self.on_ground = False



        # Yerçekimi
        self.vel_y += settings.GRAVİTY * dt
        self.y += self.vel_y * dt

        # Zemin kontrolü
        if self.y + self.height >= settings.YER_SEVİYESİ:
            self.y = settings.YER_SEVİYESİ - self.height
            self.vel_y = 0
            self.on_ground = True

        if self.on_ground:
            self.jump = False
        else:
            self.jump = True
        current_time = pygame.time.get_ticks()


    # Saldırı süresini (örneğin 300 ms) kontrol et, süre dolduysa saldırıyı bitir
        if self.attacking:
            self.current_animation = self.attack_animation
            if current_time - self.last_attack_time > 400:  # 300 ms sonra saldırı biter
                self.attacking = False
                self.attack_animation.current_frame = 0  # <--- Burası önemli
                self.attack_animation.timer = 0
        
        elif self.walk:
            self.current_animation = self.walk_animation
            
        
        elif self.jump:
            self.current_animation = self.jump_animation
        # else:
        #     self.current_animation = self.idle_animation
        



        self.current_animation.update(dt * 1000)

    def draw(self, screen):
        frame = self.current_animation.get_current_frame()
        if self.facing_left:
            frame = pygame.transform.flip(frame, True, False)

        offset_x = 50 if self.attacking else 0  
        offset_y = -20 if self.attacking else 0

        screen.blit(frame, (self.x - offset_x, self.y + offset_y))

    def get_width(self):
        return self.width
    
    def get_height(self):
        return self.height
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
