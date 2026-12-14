from src.cli import CLI
from src.game import Game
from src.player import Player, PlayerType


def main():
    players = [
        Player("You", PlayerType.HUMAN),
        Player("Ana", PlayerType.AI),
        Player("Rui", PlayerType.AI),
        Player("Eva", PlayerType.AI),
    ]
    game = Game(players, ui=CLI())
    game.start()


if __name__ == "__main__":
    main()
