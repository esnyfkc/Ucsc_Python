# Dice - count totals in user-defined number of rounds

import random

class Bin():
    def __init__(self, binIdentifier):
        self.id     = binIdentifier
        self.count  = 0
        
    def reset(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def show(self, nRoundsDone):
        # Called at the end to show the contents of this bin
        percent = int( (self.count/nRounds) * 100)
        stars = ''

        i = percent
        while(i>=0):
            stars += '*'
            i-=1
        
        if(self.id >=2):
            print(self.id,' :',stars,' ',percent,'%','(',self.count,')')


# Build a list of Bin objects            
binList = [ ]

for id in range(0,13):
    bin = Bin(id)
    binList.append(bin)
# Here, you need to write a loop that runs 13 times (0 to 12)
    # In the loop create a Bin object, and store the object in the list
    # (We won't use bin[0] or bin[1])

    
while True:
    nRounds = input('How many rounds do you want to do? (or Enter to exit): ')
    if nRounds == '':
        break
    nRounds = int(nRounds)

    # Tell each bin to reset itself, and passin the number of rounds to do
    for bin in binList:
        bin.reset()
        
    # For each round (build a loop):
    round = nRounds
    while(round>=0):
    #     roll two dice
        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)
    #     calculate the total
        diceSum = dice1 + dice2

    #     and tell the appropriate bin to increment itself
        #print('The Dice1:',dice1,' dice2:',dice2,' diceSum:',diceSum)
        bin = binList[diceSum]
        bin.increment()
        round -= 1

    print()
    print('After', nRounds, 'rounds:')
    # Tell each bin to show itself
    for bin in binList:
        bin.show(nRounds)
    print()

print('OK bye')
