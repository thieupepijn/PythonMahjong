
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
 
#print(hand.TilesInHand[0].abbrevation)



        

        
        
