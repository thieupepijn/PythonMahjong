# Tile.py

from enum import Enum

LONGESTSUITNAMELENGTH = 5

class Suits(Enum):
    Dots = 1
    Craks = 2
    Bams = 3
    
    

class Tile:
            
            def __init__(self, suit, number):
                 self.suit = suit
                 self.number = number
                
            def WriteFull(self):
                
                print(self.suit.name.ljust(LONGESTSUITNAMELENGTH + 1) + str(self.number))

    
