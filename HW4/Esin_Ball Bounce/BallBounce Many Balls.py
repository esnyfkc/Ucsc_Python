# pygame demo using Ball class, bounce many balls

# 1 - Import packages
import pygame
import pygwidgets

from pygame.locals import *
import sys
import random

from Ball import *  # bring in the Ball class code
from Drop import *

from SimpleButton import *
from SimpleText import *


# 2 - Define constants
BLACK = (0, 0, 0)
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 30
N_BALLS = 0

# 3 - Initialize the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()  # set the speed (frames per second)

# 4 - Load assets: image(s), sounds, etc.
gameInfo = pygwidgets.DisplayText(window, (window.get_rect().centerx, window.get_rect().centery), None, fontSize = 140,textColor=(255, 255, 255))

myfont = pygame.font.SysFont(None,140)
gameInfo2 = myfont.render('Hello World!', True, (255, 0, 0), (255, 255, 255))
gameInfo2rect = gameInfo2.get_rect()
gameInfo2rect.centerx = window.get_rect().centerx
gameInfo2rect.centery = window.get_rect().centery
window.blit(gameInfo2,gameInfo2rect)
#oDisplay = pygwidgets.DisplayText(window, (WINDOW_WIDTH -120, 10), '', fontSize=30)

# 5 - Initialize variables
dropList = []
ballList = []
#for oBall in range(0, N_BALLS):
    # create a ball object for each ball
def createaBall():
    oBall = Ball(window, WINDOW_WIDTH, WINDOW_HEIGHT)
    ballList.append(oBall)  # append the new ball to the list of balls  

def createaDrop():
    oDrop = Drop(window, WINDOW_WIDTH, WINDOW_HEIGHT)
    dropList.append(oDrop)  # append the new ball to the list of balls  

# create a Button for Ball
# create a Button for Drop
oCreateBallButton = SimpleButton(window,(0,0),'images/newBallDown.png','images/newBallUp.png')
oCreateDropButton = SimpleButton(window,(485,0),'images/newDropDown.png','images/newDropUp.png')

# 6 - Loop forever
while True:
    
    # 7 - Check for and handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()          

    # 8 - Do any "per frame" actions
    for oBall in ballList:
        oBall.update()  # tell each ball to update itself
        oBall.handleEvent(event)

    for oDrop in dropList:
        oDrop.update()

   # 9 - Clear the screen before drawing it again
    window.fill(BLACK)
    
    # 10 - Draw the screen elements
    for oBall in ballList:
        oBall.draw()   # tell each ball to draw itself
    oCreateBallButton.draw()

    for oDrop in dropList:
        oDrop.draw()
        
    oCreateDropButton.draw()

    # 11 - Update the screen
    pygame.display.update()

    # 12 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make PyGame wait the correct amount

    # 13 - Check for button Click
    if(oCreateBallButton.handleEvent(event)):
        createaBall()

    if(oCreateDropButton.handleEvent(event)):
        createaDrop()  

    gameInfo.setValue('HELLO HELLO HELLO HELLO ') #str(len(ballList)) + ' balls '+ ' and ' + str(len(dropList)) + ' drops ')
    gameInfo.draw()
