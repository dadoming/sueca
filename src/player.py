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
    def __init__(self, name: str):
        self.name = name
        self.hand = []
        self.id = None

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

    def play_card(self, index: int):
        if 0 <= index < len(self.hand):
            return self.hand.pop(index)
        raise IndexError("Card index out of range")
