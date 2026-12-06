# Tile.py

from enum import Enum
from random import randrange



LONGESTSUITNAMELENGTH = 5
NUMBEROFTILESPERSUIT = 9
NUMBEROFCOPIESPERTILE = 4
HANDSIZE = 14

class Suits(Enum):
    Dots = 1
    Craks = 2
    Bams = 3
    
    def __lt__(self, other):
        return self.name < other.name
    

class Tile:
            
            def __init__(self, suit, number):
                 self.suit = suit
                 self.number = number
                 
            def __lt__(self, other):
                if (self.suit == other.suit):
                    return self.number < other.number  
                else:
                    return self.suit < other.suit
                 
            def ToText(self, lineout = True):
                if lineout:
                    return self.suit.name.ljust(LONGESTSUITNAMELENGTH + 1) + str(self.number)
                else:
                    return self.suit.name+ str(self.number) 
                
            def WriteFull(self):     
                print(self.ToText())
                
            @staticmethod
            def AllTiles():
                allTiles = []   
                for kopie in range(4):
                    for number in range(1, NUMBEROFTILESPERSUIT + 1):
                        allTiles.append(Tile(Suits.Dots, number))
                        allTiles.append(Tile(Suits.Bams, number))
                        allTiles.append(Tile(Suits.Craks, number))
                return allTiles
                
        
            @staticmethod
            def DealHand(Tiles):
               hand = []
               for _ in range(HANDSIZE):
                   index = randrange(len(Tiles))
                   tile = Tiles.pop(index)
                   hand.append(tile)
               return hand
         
            @staticmethod
            def WriteTilesFull(Tiles):
                for tile in Tiles:
                    tile.WriteFull()
                    
           
                            
                                           
                                
                    
                

    
