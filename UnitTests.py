#UnitTests

import unittest
from Tile import Suits
from Tile import Tile
from Pair import Pair
from Chow import Chow
from Mahjong import Mahjong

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
        
    def test_IsMahjong(self):
        tile1 = Tile(Suits.Dots, 6)
        tile2 = Tile(Suits.Dots, 7)
        tile3 = Tile(Suits.Dots, 8)
        tile4= Tile(Suits.Craks, 6)
        tile5 = Tile(Suits.Craks, 7)
        tile6 = Tile(Suits.Craks, 8)
        tile7 = Tile(Suits.Dots, 1)
        tile8 = Tile(Suits.Dots, 1)
        tile9 = Tile(Suits.Dots, 1)
        tile10 = Tile(Suits.Dots, 10)
        tile11 = Tile(Suits.Dots, 10)
        tile12 = Tile(Suits.Dots, 10)
        tile13 = Tile(Suits.Bams, 13)
        tile14 = Tile(Suits.Bams, 13)
        tiles = [tile1, tile2, tile3, tile4, tile5, tile6, tile7, tile8, tile9, tile10, tile11, tile12, tile13, tile14]
        sortedtiles = sorted(tiles)
        self.assertTrue(Mahjong.IsMahjong(sortedtiles))        
        
        
        
    
        