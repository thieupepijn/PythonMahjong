
# Main.py

from Tile import Tile
from Pair import Pair
from Pung import Pung
from Chow import Chow


allTiles = Tile.AllTiles()


hand = sorted(Tile.DealHand(allTiles))
originalhand = hand.copy()

Tile.WriteTilesFull(hand)
print("")

pungs = Pung.FindPungs(hand)
chows = Chow.FindChows(hand)
pairs = Pair.FindPairs(hand)


if len(pungs) > 0:
    for pung in pungs:
        pung.Write()
        
print("")

if len(chows) > 0:
    for chow in chows: 
        chow.Write()
            
print("")

if len(pairs) > 0:
    for pair in pairs:
        pair.Write()
        
print(len(originalhand))