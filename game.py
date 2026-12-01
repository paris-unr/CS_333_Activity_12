from board import Board
from player import Player

class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.current_player = player1
        self.player1 = player1
        self.player2 = player2

    def make_move(self, row, col):
        pass

    def check_winner(self):
        pass

