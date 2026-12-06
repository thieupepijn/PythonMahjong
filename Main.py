
# Main.py

from Tile import Tile
from Pair import Pair
from Pung import Pung
from Chow import Chow
from Mahjong import Mahjong


allTiles = Tile.AllTiles()

#maj = Mahjong.IsMahjong(hand);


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
   

if len(chows) > 0:
    for chow in chows: 
        chow.Write()
    

if len(pairs) > 0:
    for pair in pairs:
        pair.Write()
        

print(len(originalhand))