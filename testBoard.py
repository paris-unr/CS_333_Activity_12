import unittest

from player import Player   
from board import Board
from game import Game

class test_board (unittest.TestCase):

    def test_board_update(self): #5
            board = Board()
            board.update(0, 0, "X")
            self.assertEqual(board.grid[0][0], "X")


def create_suite():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(test_game))
    suite.addTests(loader.loadTestsFromTestCase(test_board))

    return suite

if __name__ == "__main__":
    runner = unittest.TextTestRunner()
    runner.run(create_suite())
