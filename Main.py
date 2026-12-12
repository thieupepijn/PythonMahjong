
# Main.py
from Table import Table
from Hand import Hand
table = Table()



hand = Hand(table.DealHandTiles())
turncounter = 1

while not hand.IsMahjong():
    
    print("TURN: "  + str(turncounter) + ", TILES STILL ON TABLE: " + str(len(table.AllTiles)))
    print("")

    hand.WriteHand()
    print("")
    hand.WriteCombinations()
    print("")


    discardedTile = None
    while discardedTile is None:
        hand.AskDiscardQuestion()    
        discardedTileAbbrevation = input(": ")
        discardedtile = next((tile for tile in hand.TilesInHand if tile.abbrevation.casefold() == discardedTileAbbrevation.casefold()), None)
        if discardedtile != None:
            hand.DiscardTile(discardedtile)       
            hand.AddTile(table.DealHandTile())
            print(discardedtile.ToText(False) + ' discarded')
            print()
            break
        else:
            print('Invalid tile given')
    turncounter += 1
            
    
    

if hand.IsMahjong():
    print('Mahjong')
else:
    print('No Mahjong')   
        

#print(discardedTileAbbrevation)



 




        

        
        
