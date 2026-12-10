# Tile.py

from enum import Enum


LONGESTSUITNAMELENGTH = 5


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
                 self.abbrevation = self.suit.name[0] + str(number)
                 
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
            def WriteTilesFull(Tiles):
                for tile in Tiles:
                    tile.WriteFull()
                    
           
                            
                                           
                                
                    
                

    
