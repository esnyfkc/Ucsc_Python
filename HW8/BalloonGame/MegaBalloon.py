#  Balloon class

import pygame
import random
from pygame.locals import *
import pygwidgets
from BalloonConstants import *
from Balloon import *

#
#  Balloon class
#

class MegaBalloon(Balloon):

    #member varibles
    HelloString = 'Hello String'
    squeakSound = pygame.mixer.Sound('sounds/balloonSqueak.wav')
    popSound = pygame.mixer.Sound('sounds/balloonPop.wav')
     
    def __init__(self, window, maxWidth, maxHeight, ID):

        print('1: ',self.HelloString)    

        self.HelloString = 'New String'

        print('2: ',self.HelloString)    

        self.megaBalloonImage = pygwidgets.ImageCollection(window, (0,0), {'1':'images/megaBalloon1.png','2':'images/megaBalloon2.png','3':'images/megaBalloon3.png'},'1')
        self.window = window
        self.ID = ID
        super().__init__(window,maxWidth, maxHeight, ID)
        #self.megaBalloonImage = pygwidgets.Image(window, (0, 0), MegaBalloon.megaBalloonImage)
        self.clickCounter = 3
        
        self.nPoints =50
        self.speed = 5.1
        
        self.megaBalloonImage.replace(str(self.clickCounter))
        self.rect = self.megaBalloonImage.getRect()
        self.width = self.rect.width
        self.height = self.rect.height  # Position so that entire balloon is within the window

    def clickedInside(self, mousePoint):
        myRect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        if myRect.collidepoint(mousePoint):
            if self.clickCounter == 1:
                MegaBalloon.popSound.play()
                return self.nPoints
            else :
                self.clickCounter -= 1
                MegaBalloon.squeakSound.play()
                self.megaBalloonImage.replace(str(self.clickCounter))
                return 0
        else:
            return 0

    def update(self):
        self.y = self.y - self.speedY   # update y position based on our speed
        self.megaBalloonImage.setLoc((self.x, self.y))
        if self.y < -self.height:     # Off the top of the window
            return BALLOON_MISSED
        else:
            return BALLOON_MOVING

    def draw(self):
        self.megaBalloonImage.draw()