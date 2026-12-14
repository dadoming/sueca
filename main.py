from src.player import Player
from src.game import Game


players = [Player("1"), Player("2"), Player("3"), Player("4")]
game = Game(players)
game.start()
