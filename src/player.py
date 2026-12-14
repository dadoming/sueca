from enum import StrEnum


class PlayerType(StrEnum):
    HUMAN = "human"
    AI = "ai"


class Team:
    def __init__(
        self,
        players: list["Player"],
    ):
        if len(players) != 2:
            raise ValueError("A team must have exactly 2 players")
        self.players = players
        self.score = 0


class Player:
    def __init__(self, name: str, type: PlayerType):
        self.name = name
        self.hand = []
        self.id = None
        self.type = type

    def __repr__(self):
        return f"Player {self.name} with hand: {self.hand}"

    def set_id(self, id: int):
        if id < 0 or id > 3:
            raise ValueError("ID must be between 0 and 3")
        self.id = id

    def sort_hand(self):
        """Sorts hand by Suit and then by Rank in descending order"""
        self.hand.sort(
            key=lambda card: (card.suit.value, card.rank.strength), reverse=True
        )

    def pick_card(self, index: int | None = None, legal: list[int] | None = None):
        if legal is None:
            legal = list(range(len(self.hand)))
        if index is None:
            index = -1
            if self.type == PlayerType.HUMAN:
                index = int(input("> "))
            elif self.type == PlayerType.AI:
                index = legal[0]  # Simple AI: always plays the first legal card
        if index in legal:
            return self.hand.pop(index)
        raise IndexError("Illegal card index")
