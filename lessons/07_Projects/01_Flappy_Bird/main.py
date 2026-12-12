"""Imports"""

import pygame
from pathlib import Path

pygame.init()

"""Variables"""

score = 0

class Settings:
    SCREEN_WIDTH = 400
    SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")


images_dir = Path(__file__).parent / "image"

class Bird_Player(pygame.sprite.Sprite):
    def __init__(self, dwv):
            self.x = self.rect.x
            self.y = self.rect.y
            self.dwv = dwv
            self.position = (self.x, self.y)
            self.t = True
            while self.t:
                self.x = self.rect.x
                self.y = self.rect.y
                self.position = (self.x, self.y)
    def fly(self, up):
        self.speed = up
        keys = pygame.key.get_pressed

        if pygame.mouse.get_pressed or keys[pygame.K_SPACE]:
            pygame.rect.y += self.speed
        else:
            return None
    def update(self):
              self.fly(5)
              pygame.rect.y -= self.dwv

while True:
     print()