import pygame

class user:
    def __init__(self, x, y, v):
        self.pos = pygame.Vector2(x, y)
        self.v = v
        
class pipe:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 60
        self.gap = 200