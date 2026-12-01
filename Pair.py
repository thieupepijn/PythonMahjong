#Pair.py

class Pair:
    
    def _init_(self, tile1, tile2):
        self.Tile1 = tile1
        self.Tile2 = tile2
        
    def IsPair(tile1, tile2):
        if tile1.suit == tile2.suit and tile1.number == tile2.number:
            return True
        else:
            return False;

    @staticmethod
    def FindPairs(Tiles):
         pairs = []
         for index1, tile1 in enumerate(Tiles):
             for index2, tile2 in enumerate(Tiles):
                 if index2 > index1 and Pair.IsPair(tile1, tile2):
                     pairs.append(Pair(tile1, tile2))
                     return pairs
         return pairs