import pygame
import random

pygame.init()

SPRITE_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKROUND_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 2

BLUE = pygame.Color("blue")
GREEN = pygame.Color("green")
RED = pygame.Color("red")
DARKBLUE = pygame.Color("darkblue")

YELLOW = pygame.Color("yellow")
ORANGE = pygame.Color("orange")
MAGENTA = pygame.Color("magenta")
WHITE = pygame.Color("white")

class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]), random.choice([-1,1])]
    
    def update(self):
        self.rect.move_ip(self.velocity)
        BOUNDARY_HIT = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            BOUNDARY_HIT = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            BOUNDARY_HIT = True

        