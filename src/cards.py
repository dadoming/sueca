import random
from src.consts import Rank, Suit


class Card:
    def __init__(self, rank: Rank, suit: Suit):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return f"{self.rank.label}{self.suit}"

    def is_trump(self, trump_suit: Suit):
        return self.suit == trump_suit


class Deck:
    def __init__(self):
        self.cards = []
        self.create_deck()
        self.trump = Trump()

    def __repr__(self):
        return f"Deck with cards: {self.cards}"

    def create_deck(self):
        self.cards = [Card(rank, suit) for suit in Suit for rank in Rank]
        return self.cards

    def shuffle(self):
        random.shuffle(self.cards)
        return self.cards


class Trump:
    def __init__(self):
        self.suit = None

    def __repr__(self):
        return f"Trump(suit={self.suit})"

    def new_trump(self):
        self.suit = random.choice(list(Suit))
        return self.suit
