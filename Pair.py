#Pair.py

class Pair:
    
    def __init__(self, tile1, tile2):
        self.Tile1 = tile1
        self.Tile2 = tile2
        
        
    def Write(self):
        print("Pair: ", self.Tile1.ToText(), " ", self.Tile2.ToText())
        return
        
    @staticmethod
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
                     pair = Pair(tile1, tile2)
                     pairs.append(pair)
                     Tiles.pop(index2)
                     Tiles.pop(index1)
                     index1 = 0
                     index2 = 0
         return pairs