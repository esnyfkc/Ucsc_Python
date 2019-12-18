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

    
    squeakSound = pygame.mixer.Sound('sounds/balloonSqueak.wav')
    popSound = pygame.mixer.Sound('sounds/balloonPop.wav')

    def __init__(self, window, maxWidth, maxHeight, ID):
        self.megaBalloonImage = pygwidgets.ImageCollection(window, (0,0), {'1':'images/megaBalloon1.png','2':'images/megaBalloon2.png',
                                                                            '3':'images/megaBalloon3.png'},'1')
        self.window = window
        self.ID = ID
        super().__init__(window,maxWidth, maxHeight, ID)
        #self.megaBalloonImage = pygwidgets.Image(window, (0, 0), MegaBalloon.megaBalloonImage)
        self.clickCounter = 0
        
        self.nPoints =50
        self.speed = 5.1
        
 
        self.rect = self.megaBalloonImage.getRect()
        self.width = self.rect.width
        self.height = self.rect.height  # Position so that entire balloon is within the window

    def clickedInside(self, mousePoint):
        myRect = pygame.Rect(self.x, self.y, self.width, self.height)
        if myRect.collidepoint(mousePoint) and self.clickCounter == 2:
            MegaBalloon.popSound.play()
            
            return self.nPoints
        elif myRect.collidepoint(mousePoint):
            MegaBalloon.squeakSound.play()
            self.clickCounter += 1
            #MegaBalloon (3, 2, 1, gone)
           
            return 0
        
        else:
            return 0


    def draw(self):
        self.window.blit(self.megaBalloonImage, (self.x, self.y))