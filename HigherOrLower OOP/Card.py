# Card Class

import pygwidgets

class Card():

    def __init__(self, window, rank, suit, value):
        # must add code here to save away parameters in instance variables
        # and create two Image objects, one for the current card, one for the backOfCard

        self.window = window
        self.rank = rank
        self.suit = suit
        self.value = value
        self.location = (0,0)

        self.cardName = self.rank + ' of '+self.suit

        print('>>> Card Created with Name: ',self.cardName)

        self.image = pygwidgets.Image(window, self.location, 'images/BackOfCard.png')


    # You can remove the print statement below
    # These are just place holders.


    def conceal(self):
        self.image = pygwidgets.Image(self.window, self.location, 'images/BackOfCard.png')

    def setLoc(self, locTuple):
        self.location = locTuple
        self.image.setLoc(self.location)

    def reveal(self):
        self.image = pygwidgets.Image(self.window, self.location, 'images/'+self.cardName+'.png')


    def getName(self):
        return self.cardName

    def getValue(self):
        return self.value

    def draw(self):
        self.image.draw()

    # No need to change this
    def getCardNameAndValue(self):
        return self.cardName, self.value
