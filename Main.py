
# Main.py

from Tile import Suits
from Tile import Tile


allTiles = Tile.AllTiles()

for tile in allTiles:
    tile.WriteFull()