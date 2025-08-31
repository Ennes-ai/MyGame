import pygame
import settings
import sys
import bullet
import enemy


class Explosion:
    def __init__(self, x, y,sprite_sheet, frame_width, frame_height, num_frames, frame_duration=90):
        self.x = x
        self.y = y
        self.sprite_sheet = sprite_sheet
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.num_frames = num_frames
        self.frame_duration = frame_duration  # ms her kare ne kadar süre kalacak
        self.current_frame = 0
        self.timer = 0
        self.alive = True

        self.frames = []
        for i in range(num_frames):
            rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
            frame_image = self.sprite_sheet.subsurface(rect)
            self.frames.append(frame_image)

    def update(self,dt):
        # Explosion logic can be added here if needed
        if not self.alive:
            return
        self.timer += dt
        if self.timer >= self.frame_duration:
            self.timer = 0
            self.current_frame += 1
            if self.current_frame >= self.num_frames:
                self.alive = False

    def draw(self, screen):
        if self.alive:
            frame = self.frames[self.current_frame]
            # Ortalamak için:
            pos = (int(self.x - self.frame_width / 2), int(self.y - self.frame_height / 2))
            screen.blit(frame, pos)