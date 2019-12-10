# Star object

import pygame
import pygwidgets
import random


class Car():
    def __init__(self, window, loc):
        self.image = pygwidgets.Image(window, loc, 'images/car.png')
        self.startX = loc[0]
        self.startY = loc[1]
        self.x = self.startX
        self.y = self.startY
        self.rect = self.image.getRect()
        self.moving = False
   

    '''def project(self, win_width, win_height, fov, viewer_distance, perspective):
         self.rect.blit(self.image,(100-(self.image.getRect()/2, 100-(self.image.getRect()/2))))
       
        if perspective:
            factor = fov / (viewer_distance + self.z)
        else:
            factor = fov / viewer_distance
        x = self.x * factor + win_width / 2
        y = -self.y * factor + win_height / 2
        return Point3D(x, y, self.z)'''
        
    def clickedInside(self, mousePoint):
        if self.rect.collidepoint(mousePoint):
            
            self.nFrames = 10
            self.moving = True

    def update(self):
        
        if not self.moving:
            return

        
        self.image.setLoc((self.x, self.y))
        self.nFrames = self.nFrames - 1
        if self.nFrames == 0:
            self.moving = False
            self.rect = self.image.getRect()

   
    def draw(self):
        self.image.draw()