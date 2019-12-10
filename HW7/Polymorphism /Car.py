# Star object

import pygame
import pygwidgets
import random


class Car():
    def __init__(self, window, loc):
        self.image = pygwidgets.Image(window, loc, 'images/car.png')
        self.rect = self.image.getRect()

        self.newScale = 100
        self.scaleFactor = 0
        
    def clickedInside(self, mousePoint):
         clicked =  self.rect.collidepoint(mousePoint)
         if clicked and self.scaleFactor == 0:
             self.scaleFactor = 1
            
    def update(self):
        if self.scaleFactor == 0:
            return

        #Increase the scale as long as the currentscale is less than 200%
        if(self.scaleFactor >0 and self.newScale <= 200):
            self.newScale += 10
            if (self.newScale > 200):
                self.scaleFactor = -1

        #Decrease the scale as long as the currentscale is greater than 100%
        if (self.scaleFactor < 0 and self.newScale >= 100):
            self.newScale -= 10
            if (self.newScale == 100):
                self.scaleFactor = 0
        
        self.image.scale(self.newScale)

   
    def draw(self):
        self.image.draw()