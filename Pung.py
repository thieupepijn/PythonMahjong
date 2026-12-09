#Pung.py

class Pung:
    
    def __init__(self, tile1, tile2, tile3):
        self.Tile1 = tile1
        self.Tile2 = tile2
        self.Tile3 = tile3
        
    def __lt__(self, other):
        return self.Tile1 < other.Tile1
        
    def Write(self):
        print("Pung: ", self.Tile1.ToText(False), self.Tile2.ToText(False), self.Tile3.ToText(False))
        return
        
    @staticmethod
    def IsPung(tile1, tile2, tile3):
        if tile1.suit == tile2.suit and tile2.suit == tile3.suit and tile1.number == tile2.number and tile2.number == tile3.number:
            return True
        else:
            return False
        
    @staticmethod
    def FindPung(Tiles):
        for index1, tile1 in enumerate(Tiles):
            for index2, tile2 in enumerate(Tiles):
                for index3, tile3 in enumerate(Tiles):
                      if index2 > index1 and index3 > index2 and Pung.IsPung(tile1, tile2, tile3):
                          pung = Pung(tile1, tile2, tile3)
                          Tiles.pop(index3)
                          Tiles.pop(index2)
                          Tiles.pop(index1)
                          return pung
        
    @staticmethod
    def FindPungs(Tiles):
         pungs = []
         while (pung := Pung.FindPung(Tiles)) is not None:
             pungs.append(pung)
         return pungs

         

