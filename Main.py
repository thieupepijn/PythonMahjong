
# Main.py

from Tile import Tile
from Pair import Pair


allTiles = Tile.AllTiles()


hand = sorted(Tile.DealHand(allTiles))

Tile.WriteTilesFull(hand)
print("")
pairs = Pair.FindPairs(hand)

if len(pairs) > 0:
    for pair in pairs:
        pair.Write()