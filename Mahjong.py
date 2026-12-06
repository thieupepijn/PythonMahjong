#Mahjong

from Pair import Pair
from Pung import Pung
from Chow import Chow


class Mahjong:
    
    def __init__(self, tiles):
        self.tiles = tiles
        
    
    @staticmethod
    def IsMahjong(tiles):
       pungs = Pung.FindPungs(tiles)
       chows = Chow.FindChows(tiles)
       pairs = Pair.FindPairs(tiles)
       if (len(pungs) + len(chows) > 3) and (len(pairs) == 1):
           return True
       else :
           return False
       
        
    