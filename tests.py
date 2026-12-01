import unittest

from player import Player   
from board import Board
from game import Game


class test_game (unittest.TestCase):    

    def test_turn(self): #1
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1, player2)
        game.make_move(0, 0)
        self.assertEqual(game.board.grid[0][0], "X")
        self.assertEqual(game.current_player, player2)

    def test_winner_row (self): #2
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1, player2)
        game.board.grid[0][0] = "X"
        game.make_move(1, 0)  # O
        game.make_move(0, 1)  # X
        game.make_move(1, 1)  # O
        game.make_move(0, 2)  # X wins
        self.assertEqual(game.check_winner(), "X")

    def test_winner_column(self): #2
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1, player2)
        game.make_move(0, 0)  # X
        game.make_move(1, 0)  # O
        game.make_move(0, 1)  # X
        game.make_move(1, 1)  # O
        game.make_move(0, 2)  # X wins
        self.assertEqual(game.check_winner(), "X")

    def test_winner_diagonal(self): #2
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1, player2)
        game.make_move(0, 0)  # X
        game.make_move(0, 1)  # O
        game.make_move(1, 1)  # X
        game.make_move(0, 2)  # O
        game.make_move(2, 2)  # X wins
        self.assertEqual(game.check_winner(), "X")
    
    def test_draw(self): #3
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1,player2)
        game.make_move(0,0) #X
        game.make_move(2,2) #O
        game.make_move(1,1) #X
        game.make_move(2,1) #O 
        game.make_move(2,0) #X
        game.make_move(1,0) #O
        game.make_move(0,1) #X
        game.make_move(0,2) #O
        game.make_move(1,2) #X
        self.assertEqual(game.check_winner(), "Draw")

    def test_invalid_move(self): #4
        player1 = Player("X", "Player 1")
        player2 = Player("O", "Player 2")
        game = Game(player1, player2)
        game.make_move(0, 0)  # X
        with self.assertRaises(ValueError):
            game.make_move(0, 0)  # O tries to move in the same spot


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
