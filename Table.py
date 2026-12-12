#Pair.py

from Tile import Suits
from Tile import Tile
from random import randrange

NUMBEROFTILESPERSUIT = 9
NUMBEROFCOPIESPERTILE = 4
HANDSIZE = 14

class Table:
    
    def __init__(self):   
        self.AllTiles = []
        for kopie in range(NUMBEROFCOPIESPERTILE):
            for number in range(1, NUMBEROFTILESPERSUIT + 1):
                self.AllTiles.append(Tile(Suits.Dots, number))
                self.AllTiles.append(Tile(Suits.Bams, number))
                self.AllTiles.append(Tile(Suits.Craks, number))
        
    def DealHandTiles(self):
       hand = []
       for _ in range(HANDSIZE):
           index = randrange(len(self.AllTiles))
           tile = self.AllTiles.pop(index)
           hand.append(tile)
       return hand
   
    def DealHandTile(self):
        index = randrange(len(self.AllTiles))
        tile = self.AllTiles.pop(index)
        return tile   

