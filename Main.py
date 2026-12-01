
# Main.py

from Tile import Tile


allTiles = Tile.AllTiles()

#for tile in allTiles:
#    tile.WriteFull()

hand = Tile.DealHand(allTiles)
Tile.WriteTilesFull(hand)