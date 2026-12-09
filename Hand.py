#Hand.py
from Pair import Pair
from Pung import Pung
from Chow import Chow
from Tile import Tile

class Hand:
    
    
    def __init__(self, tiles):
        self.TilesInHand = sorted(tiles)
        self.TilesForCombinationCalculations =  tiles;
        self.Pungs = sorted(Pung.FindPungs(self.TilesForCombinationCalculations))
        self.Chows = sorted(Chow.FindChows(self.TilesForCombinationCalculations))
        self.Pairs = sorted(Pair.FindPairs(self.TilesForCombinationCalculations))
        
    def WriteHand(self):
        Tile.WriteTilesFull(self.TilesInHand)
        
        
    
    def WriteCombinations(self):
        if len(self.Pungs) > 0:
            for pung in self.Pungs:
                pung.Write()
   
        if len(self.Chows) > 0:
            for chow in self.Chows: 
                chow.Write()
    
        if len(self.Pairs) > 0:
            for pair in self.Pairs:
                pair.Write()
        
    def IsMahjong(self):
       if (len(self.Pungs) + len(self.Chows) > 3) and (len(self.Pairs) == 1):
           return True
       else :
           return False
    
    
    