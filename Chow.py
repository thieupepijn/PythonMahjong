#Chow.py

class Chow:
    
    def __init__(self, tile1, tile2, tile3):
        self.Tile1 = tile1
        self.Tile2 = tile2
        self.Tile3 = tile3
        
    def Write(self):
        print("Chow: ", self.Tile1.ToText(), " ", self.Tile2.ToText() + " " + self.Tile3.ToText())
        return
        
    @staticmethod
    def IsChow(tile1, tile2, tile3):
        if tile1.suit == tile2.suit and tile2.suit == tile3.suit and tile2.number == tile1.number + 1 and tile3.number == tile2.number + 1:
            return True
        else:
            return False
        
    @staticmethod
    def FindChows(Tiles):
         chows = []
         for index1, tile1 in enumerate(Tiles):
             for index2, tile2 in enumerate(Tiles):
                 for index3, tile3 in enumerate(Tiles):
                     if index2 > index1 and index3 > index2 and Chow.IsChow(tile1, tile2, tile3):
                         chow = Chow(tile1, tile2, tile3)
                         chows.append(chow)
                         Tiles.pop(index3)
                         Tiles.pop(index2)
                         Tiles.pop(index1)
                         index1 = 0
                         index2 = 0
                         index3 = 0
         return chows


