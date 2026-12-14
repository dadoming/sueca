from src.player import Player, Team
from src.cards import Deck
from src.consts import HAND_SIZE


class Game:
    def __init__(self, players: list[Player]):
        self.players = players
        self.set_players_ids()
        self.generate_teams()
        self.deck = Deck()
        self.current_player_index = 0

    def start(self):
        self.deck.shuffle()
        self.deck.trump.new_trump()
        self.deal_hands()
        self.loop()

    def generate_teams(self):
        if len(self.players) != 4:
            raise ValueError("There must be exactly 4 players to form teams")
        self.teams = [
            Team([self.players[0], self.players[2]]),
            Team([self.players[1], self.players[3]]),
        ]

    def get_current_player(self):
        return self.get_player_by_id(self.current_player_index)

    def set_players_ids(self):
        for i, player in enumerate(self.players):
            player.set_id(i)

    def get_player_by_id(self, id: int):
        for player in self.players:
            if player.id == id:
                return player
        raise ValueError(f"No player with ID {id}")

    def deal_hands(self):
        for player in self.players:
            player.hand = [self.deck.cards.pop() for _ in range(HAND_SIZE)]
            player.sort_hand()

    def get_trump_suit(self):
        return self.deck.trump.suit

    def loop(self):
        while True:
            current_player = self.get_current_player()
            current_player.play_card(int(input("> ")))
            print(f"Current player: {current_player}")
            print(f"Hand: {current_player.hand}")
            # Move to the next player
            self.current_player_index = (self.current_player_index + 1) % len(
                self.players
            )
