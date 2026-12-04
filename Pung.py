#Pung.py

class Pung:
    
    def __init__(self, tile1, tile2, tile3):
        self.Tile1 = tile1
        self.Tile2 = tile2
        self.Tile3 = tile3
        
    def Write(self):
        print("Pung: ", self.Tile1.ToText(), " ", self.Tile2.ToText() + " " + self.Tile3.ToText())
        return
        
    @staticmethod
    def IsPung(tile1, tile2, tile3):
        if tile1.suit == tile2.suit and tile2.suit == tile3.suit and tile1.number == tile2.number and tile2.number == tile3.number:
            return True
        else:
            return False
        
    @staticmethod
    def FindPungs(Tiles):
         pungs = []
         for index1, tile1 in enumerate(Tiles):
             for index2, tile2 in enumerate(Tiles):
                 for index3, tile3 in enumerate(Tiles):
                     if index2 > index1 and index3 > index2 and Pung.IsPung(tile1, tile2, tile3):
                         pung = Pung(tile1, tile2, tile3)
                         pungs.append(pung)
                         Tiles.pop(index3)
                         Tiles.pop(index2)
                         Tiles.pop(index1)
                         index1 = 0
                         index2 = 0
                         index3 = 0
         return pungs

