#Hand.py
from Pair import Pair
from Pung import Pung
from Chow import Chow
from Tile import Tile
import bisect 
import copy

class Hand:
    
    
    def __init__(self, tiles):
        self.TilesInHand = sorted(tiles)
        self.TilesForCombinationCalculations =  copy.deepcopy(tiles);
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
                
    def AskDiscardQuestion(self):
        questionstart = 'Which tile do you want to discard: '
        abbrevations = []
        for tile in self.TilesInHand:
            abbrevations.append(tile.abbrevation)
        if len(abbrevations) > 1:
            print(questionstart + ', '.join(abbrevations[:-1]) + ' or ' + abbrevations[-1] + ' ? ')
        else:
            print(questionstart + 'abbrevations[0]' + ' ? ') #shouldn't happen
            
    def DiscardTile(self, Tile):
        self.TilesInHand.remove(Tile)
        
    def AddTile(self, Tile):
        bisect.insort(self.TilesInHand, Tile)
        self.TilesForCombinationCalculations = copy.deepcopy(self.TilesInHand)
        self.Pungs = sorted(Pung.FindPungs(self.TilesForCombinationCalculations))
        self.Chows = sorted(Chow.FindChows(self.TilesForCombinationCalculations))
        self.Pairs = sorted(Pair.FindPairs(self.TilesForCombinationCalculations))
    
        
    def IsMahjong(self):
       if (len(self.Pungs) + len(self.Chows) > 3) and (len(self.Pairs) == 1):
           return True
       else :
           return False
    
    
    