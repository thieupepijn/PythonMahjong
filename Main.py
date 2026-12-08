
# Main.py

from Tile import Tile
from Table import Table
from Pair import Pair
from Pung import Pung
from Chow import Chow
from Mahjong import Mahjong

table = Table()



hand = sorted(table.DealHand())
originalhand = hand.copy()


mahjong = Mahjong.IsMahjong(hand.copy());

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
        

        
        
