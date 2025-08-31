import pygame
import settings

class Animation():
    def __init__(self, sprite_sheet, frame_width, frame_height, num_frames, frame_duration,width, height):
        self.frames = []
        self.frame_duration = frame_duration  # Her kare ne kadar süre gösterilecek (ms)
        self.current_frame = 0
        self.timer = 0
        self.width = width
        self.height = height

        # Sprite sheet'ten kareleri al
        for i in range(num_frames):
            rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
            frame = sprite_sheet.subsurface(rect)
            frame = pygame.transform.scale(frame, (self.width,self.height))  # Kare boyutunu ayarla
            self.frames.append(frame)

    def update(self, dt):
        self.timer += dt
        if self.timer >= self.frame_duration:
            self.timer = 0
            self.current_frame = (self.current_frame + 1) % len(self.frames)

    def get_current_frame(self):
        return self.frames[self.current_frame]
