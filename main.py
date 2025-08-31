import pygame
import settings
import sys
import random
import enemy 
import bullet
import explosion
import animation
from player import Player


def get_random_enemy():
    r = random.random()
    x = random.randint(100, settings.GENİSLİK - 100)
    y = 200

    if r < 0.6:
        return enemy.Enemy(x, y)
    elif r < 0.9:
        return enemy.Enemy(x, y)
    else:
        return enemy.Enemy(x, y)

def load_background(channel,sound):
    pygame.mixer.init()
    channel.play(sound, loops=-1)  # Sonsuz döngüde çal
    channel.set_volume(0.1)  # Ses seviyesini ayarla, 0.0 (sessiz) ile 1.0 (tam ses) arasında
    

    image = pygame.image.load(settings.BACKGROUND)
    return pygame.transform.scale(image, (settings.GENİSLİK, settings.YÜKSEKLİK))

def draw_healt_bar(x,y,healt,max_healt,surface,color = settings.GREEN):
    pygame.draw.rect(surface,settings.RED,(x,y,100,10)) # Arka plan
    fill = (healt/max_healt) * 100 # yüzeydeki doluluk
    pygame.draw.rect(surface,color,(x,y,fill,10)) # Can dololuğu

def draw_text(screen, text, size, color, center):
    font = pygame.font.SysFont(None, size)
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=center)
    screen.blit(rendered, rect)

def countdown(screen):
    for i in range(3, 0, -1):
        screen.fill((0, 0, 0))
        draw_text(screen, str(i), 100, (255, 255, 255), (settings.GENİSLİK//2, settings.YÜKSEKLİK//2))
        pygame.display.flip()
        pygame.time.delay(1000)
    screen.fill((0, 0, 0))
    draw_text(screen, "Başla!", 100, (0, 255, 0), (settings.GENİSLİK//2, settings.YÜKSEKLİK//2))
    pygame.display.flip()
    

    pygame.display.quit()  # Bu pencereyi kapat
    main()

def start():
    pygame.init()
    screen2 = pygame.display.set_mode((settings.GENİSLİK, settings.YÜKSEKLİK))
    pygame.display.set_caption("Oyuna Başla")

    button_rect = pygame.Rect(0, 0, 300, 100)
    button_rect.center = (settings.GENİSLİK // 2, settings.YÜKSEKLİK // 2)

    running = True
    while running:
        screen2.fill((30, 30, 30))
        pygame.draw.rect(screen2, (100, 100, 255), button_rect, border_radius=15,)
        draw_text(screen2, "Oyuna Başla", 50, (255, 255, 255), button_rect.center)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    countdown(screen2)
                    running = False


def main():
    pygame.init()
    screen = pygame.display.set_mode((settings.GENİSLİK, settings.YÜKSEKLİK))
    pygame.display.set_caption("Player Test")
    clock = pygame.time.Clock()

    


    bullets = []
    enemies = []
    explosions = []

    feller = enemy.Enemy(x=800, y=200)
    enemies.append(feller)
    
    bullet_sound = pygame.mixer.Sound(settings.BULLET_SOUND)
    enemy_dead_sound = pygame.mixer.Sound(settings.ENEMY_DEAD_SOUND)
    hit_sound = pygame.mixer.Sound(settings.HİT_SOUND)
    background_sound = pygame.mixer.Sound("sound/background-music.mp3")
    axe_sound = pygame.mixer.Sound(settings.axe_sound)

    channel_background_music = pygame.mixer.Channel(0)  # Arka plan için
    channel_bullet_sound = pygame.mixer.Channel(1)  # Mermi sesi için
    channel_enemy_dead_sound = pygame.mixer.Channel(2)  # Düşman ölüm sesi için
    channel_hit_sound = pygame.mixer.Channel(3)  # Vuruş sesi için
    channel_axe_sound = pygame.mixer.Channel(4)  # balta sesi için

    channel_axe_sound.set_volume(0.5)

    pygame.mixer.set_num_channels(8)  # max 8 kanal olsun


    explosion_sprite_sheet = pygame.image.load("graphics/explosion/spritsheet.png").convert_alpha()
    # .convert_alpha() ifadesi, transparan (şeffaf) piksellerin düzgün görünmesini sağlar.
    idle_sheet = pygame.image.load(settings.ıdle_sheet).convert_alpha()
    idle_animation = animation.Animation(idle_sheet, frame_width=int(315 / 9), frame_height=76, num_frames=9, frame_duration=100,width=70, height=100)
    attack_sheet = pygame.image.load(settings.Attack).convert_alpha()
    attack_animation = animation.Animation(attack_sheet, frame_width=int(760 / 8), frame_height= 87, num_frames=8, frame_duration=50,width=195, height=87*(100/76))  
    walk_sheet = pygame.image.load(settings.walk).convert_alpha()
    walk_animation = animation.Animation(walk_sheet, frame_width=int(488 / 8), frame_height= 79, num_frames=8, frame_duration=200,width=122, height=79*(100/76))
    jump_sheet = pygame.image.load(settings.jump).convert_alpha()
    jump_animation = animation.Animation(jump_sheet, frame_width=int(630/9),frame_height=80 , num_frames=9, frame_duration=200,width=140,height=80*(100/76))

    background = load_background(channel_background_music,sound=background_sound)
    player = Player(100, settings.YER_SEVİYESİ -70,idle_animation=idle_animation,attack_animation=attack_animation,walk_animation=walk_animation,jump_animation=jump_animation)

    last_shot_time = 0
    shot_cooldown = 100  # milisaniye
    axe_shoot = 100

    # Tüm düşmanları güncelle ve çiz
    
    running = True
    while running:
        keys = pygame.key.get_pressed()
        screen.blit(background, (0, 0))
        dt = clock.tick(settings.FPS) / 1000  # saniye cinsinden
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Sol fare tuşu
                    if pygame.time.get_ticks() - last_shot_time > shot_cooldown:
                        last_shot_time = pygame.time.get_ticks()
                        channel_bullet_sound.play(bullet_sound)

                        # Oyuncunun baktığı yöne göre mermi fırlat
                        if player.facing_left:
                            bul = bullet.Bullet(player.x, player.y + player.height // 2, direction=-1)
                        else:
                            bul = bullet.Bullet(player.x + player.width, player.y + player.height // 2, direction=1)
                        bullets.append(bul)

                if event.button == 3:  # Sağ fare tuşu
                    if not player.attacking:
                        channel_axe_sound.play(axe_sound)
                        player.attacking = True
                        player.last_attack_time = pygame.time.get_ticks()
                        player.attack_duration = 300
        for e in enemies:
            e.update(dt)
            e.draw(screen)
            if e.health <= 0:
                channel_enemy_dead_sound.play(enemy_dead_sound)
                explosion_instance = (explosion.Explosion(e.x + e.width // 2, e.y + e.height // 2 - 20,
                                      explosion_sprite_sheet,
                                      frame_width=128, frame_height=128,
                                      num_frames=12))
                explosions.append(explosion_instance)
                enemies.remove(e)
                feller = enemy.Enemy(x=random.randint(100, settings.GENİSLİK - 100), y=200)
                enemies.append(feller)
            if len(enemies) == 0:
                feller = enemy.Enemy(x=random.randint(100, settings.GENİSLİK - 100), y=200)
                enemies.append(feller)

        # Düşmanlara mermi çarpması kontrol        
        for b in bullets:
            b.update(dt)
            b.draw(screen)
            if b.x < 0 or b.x > settings.GENİSLİK:
                bullets.remove(b)
                continue
            for e in enemies:
                if e.get_rect().colliderect(b.get_rect()):
                    if pygame.time.get_ticks() - last_shot_time > shot_cooldown:
                        last_shot_time = pygame.time.get_ticks()
                        channel_hit_sound.play(hit_sound)
                    e.take_damage(10)  # Mermi hasarı
                    bullets.remove(b)     
                if player.get_rect().colliderect(e.get_rect()):
                    if player.x < e.x:
                        player.knockback = -settings.PLAYER_KNOCKBACK
                    else:
                        player.knockback = settings.PLAYER_KNOCKBACK
                #Eğer düşman oyuncuya çarparsa
           
                        # Üstüne gidilecek!
                    
                    # çarpışmalar yapılacak, düşman oyuncuya çarparsa hasar verecek
        # if abs(player.knockback) > 1:
        #     player.x += player.knockback * dt
        #     # Knockback'i azalt
        #     if player.knockback > 0:
        #         player.knockback -= 400 * dt
        #     else:
        #         player.knockback += 400 * dt
        # else:
        #     player.knockback = 0  # Çok küçükse sıfırla

        for exp in explosions[:]:
            exp.update(dt *1000)  # dt saniye cinsinden, ms lazım
            exp.draw(screen)
            if not exp.alive:
                explosions.remove(exp)

        if player.attacking:
        # Kılıç menzili örnek olarak oyuncunun sağında 50px genişliğinde dikdörtgen
            if keys[pygame.K_a]:
                sword_hitbox = pygame.Rect(player.x - 50, player.y, 50, player.height)
                for e in enemies:
                    if sword_hitbox.colliderect(e.get_rect()):
                        if pygame.time.get_ticks() - player.last_attack_time > axe_shoot:
                            e.take_damage(0.8)  # Kılıç hasarı

            else:
                sword_hitbox = pygame.Rect(player.x + player.width, player.y, 50, player.height)
                for e in enemies:
                    if sword_hitbox.colliderect(e.get_rect()):
                         if pygame.time.get_ticks() - player.last_attack_time > axe_shoot:
                            e.take_damage(0.8)  # Kılıç hasarı
                            

        player.update(keys, dt)
        player.draw(screen)
        draw_healt_bar(x=player.x, y=player.y - 20, healt=player.health, max_healt=settings.PLAYER_HEALTH, surface=screen, )
        draw_healt_bar(x=feller.x, y=feller.y - 20, healt=feller.health, max_healt=settings.ENEMY_HEALTH, surface=screen)
        pygame.display.flip()
        pygame.display.update()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()