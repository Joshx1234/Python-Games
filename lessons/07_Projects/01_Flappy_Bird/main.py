"""Imports"""

import pygame
from pathlib import Path

"""Variables"""

score = 0


class Bird_Player(pygame.sprite.Sprite):
    def __init__(self, velocity):
            self.x = self.rect.x
            self.y = self.rect.y
            self.velocity = velocity
            self.position = (self.x, self.y)
            t = True
            while t:
                self.x = self.rect.x
                self.y = self.rect.y
                self.position = (self.x, self.y)
    def fly(self, speed):
         pass      