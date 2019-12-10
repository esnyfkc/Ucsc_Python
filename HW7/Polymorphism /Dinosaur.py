# Star object

import pygame
import pygwidgets
import random


class Dinosaur():
    def __init__(self, window, loc):
        self.image = pygwidgets.ImageCollection(window, loc, {'1':'images/Dino/f1.png','2':'images/Dino/f2.png',
        '3':'images/Dino/f3.png','4':'images/Dino/f4.png','5':'images/Dino/f5.png',
        '6':'images/Dino/f6.png','7':'images/Dino/f7.png','8':'images/Dino/f8.png',
        '9':'images/Dino/f9.png','10':'images/Dino/f10.png','11':'images/Dino/f11.png',
        '12':'images/Dino/f12.png','13':'images/Dino/f13.png','14':'images/Dino/f14.png','15':'images/Dino/f15.png',
        '16':'images/Dino/f16.png','17':'images/Dino/f17.png'},'1')
        self.rect = self.image.getRect()
        self.animating = False 
        

        
        
    def clickedInside(self, mousePoint):
        
         if self.rect.collidepoint(mousePoint) :
            self.animating = True
            self.nFrames = 1
            
            
    def update(self):
        
        if self.animating == False:
            return
        
        self.image.replace(str(self.nFrames))
        self.nFrames = self.nFrames +1
        if self.nFrames == 17:
            self.animating = False
            
    
   
    def draw(self):
        self.image.draw()