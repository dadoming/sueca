from enum import Enum, StrEnum

DECK_SIZE = 40
HAND_SIZE = 10


class Rank(Enum):
    TWO = (1, "2", 0)
    THREE = (2, "3", 0)
    FOUR = (3, "4", 0)
    FIVE = (4, "5", 0)
    SIX = (5, "6", 0)
    QUEEN = (6, "Q", 2)
    JACK = (7, "J", 3)
    KING = (8, "K", 4)
    SEVEN = (9, "7", 10)
    ACE = (10, "A", 11)

    def __init__(self, strength, label, points):
        self.strength = strength
        self.label = label
        self.points = points

    def __str__(self):
        return self.label


class Suit(StrEnum):
    CLUBS = "♧"
    DIAMONDS = "♢"
    HEARTS = "♡"
    SPADES = "♤"
