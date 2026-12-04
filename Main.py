
# Main.py

from Tile import Tile
from Pair import Pair
from Pung import Pung


allTiles = Tile.AllTiles()


hand = sorted(Tile.DealHand(allTiles))
originalhand = hand.copy()

Tile.WriteTilesFull(hand)
print("")

pungs = Pung.FindPungs(hand)
pairs = Pair.FindPairs(hand)


if len(pungs) > 0:
    for pung in pungs:
        pung.Write()
        
print("")

if len(pairs) > 0:
    for pair in pairs:
        pair.Write()
        
print(len(originalhand))