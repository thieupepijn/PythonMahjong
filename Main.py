
# Main.py

from Tile import Tile
from Pair import Pair


allTiles = Tile.AllTiles()

#for tile in allTiles:
#    tile.WriteFull()

hand = Tile.DealHand(allTiles)
Tile.WriteTilesFull(hand)
print("")
pairs = Pair.FindPairs(hand)

if len(pairs) > 0:
    pairs[0].Write();