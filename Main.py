
# Main.py

from Tile import Suits
from Tile import Tile


tile1 = Tile(Suits.Bams, 8)
tile2 = Tile(Suits.Craks, 5)
tile3 = Tile(Suits.Dots, 2)
tile4 = Tile(Suits.Dots, 4)

#print(tile1.suit.name);

#tile1.WriteFull()
#tile2.WriteFull()

allTiles = []
allTiles.append(tile1)
allTiles.append(tile2)
allTiles.append(tile3)
allTiles.append(tile4)

for tile in allTiles:
    tile.WriteFull()