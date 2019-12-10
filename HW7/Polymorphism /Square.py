# Square class

import pygame
import pygwidgets

import random

# set up the colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


class Square():

    def __init__(self, window,loc):
        print("Clicked init")
        self.window = window
        
        self.widthAndHeight = random.randrange(10, 100)
        self.newWidthAndHeight = self.widthAndHeight

        self.color = random.choice((RED, GREEN, BLUE))
        self.x = loc[0]
        self.y = loc[1]
        self.animating = False
        self.rect = pygame.Rect(self.x, self.y, self.widthAndHeight, self.widthAndHeight)
        self.type = 'Square'
        
    def clickedInside(self, mousePoint):
        clicked = self.rect.collidepoint(mousePoint)
        if clicked and not self.animating:
            self.animating = True
            self.color = random.choice((RED, GREEN, BLUE))
            self.newWidthAndHeight = random.randrange(10, 100)
        
        return clicked

    def update(self):
        if not self.animating:
            return

        if self.newWidthAndHeight > self.widthAndHeight:
            self.widthAndHeight += 1
            self.rect = pygame.Rect(self.x, self.y, self.widthAndHeight, self.widthAndHeight)
        elif self.newWidthAndHeight < self.widthAndHeight:
            self.widthAndHeight -= 1
            self.rect = pygame.Rect(self.x, self.y, self.widthAndHeight, self.widthAndHeight)
        else: 
            self.animating = False

    def draw(self):
        pygame.draw.rect(self.window, self.color, (self.x, self.y, self.widthAndHeight, self.widthAndHeight))
