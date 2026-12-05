#UnitTests

import unittest
from Tile import Suits
from Tile import Tile
from Pair import Pair
from Chow import Chow

class TestMethods(unittest.TestCase):
    
    
    def test_IsPairPositiefSuitsSameNumbersSame(self):
        tile1 = Tile(Suits.Bams, 3)
        tile2 = Tile(Suits.Bams, 3)       
        self.assertTrue(Pair.IsPair(tile1, tile2))
        
    
    def test_IsPairNegatiefSuitsSameNumbersDifferent(self):
        tile1 = Tile(Suits.Bams, 3)
        tile2 = Tile(Suits.Bams, 4)       
        self.assertFalse(Pair.IsPair(tile1, tile2))
        
    
    def test_IsPairNegatiefSuitsDifferentNumbersSame(self):
        tile1 = Tile(Suits.Craks, 3)
        tile2 = Tile(Suits.Bams, 3)       
        self.assertFalse(Pair.IsPair(tile1, tile2))
        
    def test_IsChowPositive(self):
        tile1 = Tile(Suits.Dots, 6)
        tile2 = Tile(Suits.Dots, 7)
        tile3 = Tile(Suits.Dots, 8)
        self.assertTrue(Chow.IsChow(tile1, tile2, tile3))
        
    
        