import pygame
from pygame.locals import *
import random

# BALL CLASS 
class Ball():

    def __init__(self, window, windowWidth, windowHeight):
        self.window = window  # remember the window, so we can draw later
        self.windowWidth = windowWidth
        self.windowHeight = windowHeight

        self.ballImage = pygame.image.load("images/ball.png")
        # A rect is made up of [x, y, width, height]
        ballRect = self.ballImage.get_rect()
        self.width = ballRect[2]
        self.height = ballRect[3]
        self.maxWidth = windowWidth - self.width
        self.maxHeight = windowHeight - self.height
        
        # Pick a random starting position 
        self.x = random.randrange(0, self.maxWidth)
        self.y = random.randrange(0, self.maxHeight)


        self.loc = (self.x,self.y)
        self.rect = self.ballImage.get_rect()
        self.rect.left = self.loc[0]
        self.rect.top = self.loc[1]


        # Choose a random speed in both the x and y directions
        self.xSpeed = random.randrange(-3, 3)
        
        if(self.xSpeed == 0):
            self.xSpeed = 3  

        self.ySpeed = random.randrange(-3, 3)
        if(self.ySpeed == 0):
            self.ySpeed = 3

        # used to track the state of the button
        self.buttonDown = False # is the button currently pushed down?
        self.mouseOverButton = False # is the mouse currently hovering over the button?
        self.lastMouseDownOverButton = False # was the last mouse down event over the button? (Tracks clicks.)
        self.mouseIsDown = False

    def update(self):
        # check for hitting a wall.  If so, change that direction
        if (self.x < 0) or (self.x > self.maxWidth):
            self.xSpeed = -self.xSpeed

        if (self.y < 0) or (self.y > self.maxHeight):
            self.ySpeed = -self.ySpeed

        # update the balls x and y, based on the speed in two directions
        self.x = self.x + self.xSpeed
        self.y = self.y + self.ySpeed

        self.rect.left = self.x
        self.rect.top = self.y

    def handleEvent(self, eventObj):
        # This method will return True if user clicks the button.
        # Normally returns False.

        if eventObj.type not in (MOUSEMOTION, MOUSEBUTTONUP, MOUSEBUTTONDOWN) :
            # The button only cares bout mouse-related events 
            return False

        clicked = False

        eventPointInButtonRect = self.rect.collidepoint(eventObj.pos)
        if (not self.mouseOverButton) and eventPointInButtonRect:
            # if mouse has entered the button:
            self.mouseOverButton = True

        elif self.mouseOverButton and (not eventPointInButtonRect):
            # if mouse has exited the button:
            self.mouseOverButton = False

        if eventPointInButtonRect:
            if eventObj.type == MOUSEBUTTONDOWN:
                self.buttonDown = True
                self.lastMouseDownOverButton = True
        else:
            if eventObj.type in (MOUSEBUTTONUP, MOUSEBUTTONDOWN):
                # if an up/down happens off the button, then the next up won't cause mouseClick()
                self.lastMouseDownOverButton = False

        if eventObj.type == MOUSEBUTTONDOWN:
            self.mouseIsDown = True
            
        # mouse up is handled whether or not it was over the button
        doMouseClick = False
        if eventObj.type == MOUSEBUTTONUP:
            self.mouseIsDown = False
            if self.lastMouseDownOverButton:
                doMouseClick = True
            self.lastMouseDownOverButton = False

            if self.buttonDown:
                self.buttonDown = False

            if doMouseClick:
                self.buttonDown = False
                clicked = True

        if(clicked):    
            self.ySpeed = -self.ySpeed
            self.xSpeed = -self.xSpeed

    def draw(self):
        self.window.blit(self.ballImage, (self.x, self.y))
