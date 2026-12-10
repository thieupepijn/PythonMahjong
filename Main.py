
# Main.py
from Table import Table
from Hand import Hand
table = Table()



hand = Hand(table.DealHandTiles())
hand.WriteHand()
print("")
hand.WriteCombinations()
print("")

if hand.IsMahjong():
    print('Mahjong')
else:
    print('No Mahjong')
 
hand.AskDiscardQuestion()    
 
discardedTileAbbrevation = input(": ")

discardedtile = next((tile for tile in hand.TilesInHand if tile.abbrevation == discardedTileAbbrevation), None)
if discardedtile != None:
    print(discardedtile.ToText(False) + ' discarded')
else:
    print('Invalid tile given')
        


#print(discardedTileAbbrevation)




        

        
        
