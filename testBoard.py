import unittest

from player import Player   
from board import Board
from game import Game

class test_board (unittest.TestCase):

    def test_board_update(self): #5
            board = Board()
            board.update(0, 0, "X")
            self.assertEqual(board.grid[0][0], "X")

if __name__ == "__main__":
    unittest.main()
