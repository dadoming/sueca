from src.player import Player, PlayerType, Team
from src.cards import Deck
from src.consts import HAND_SIZE


class Round:
    def __init__(self, trump_suit):
        self.trump_suit = trump_suit
        self.player_idx_first_card = None
        self.cards_played = []
        self.score = 0
        self.winner_idx = None

    def play_card(self, player_idx: int | None, card):
        if player_idx is None:
            raise ValueError("Player index must be provided")
        if self.player_idx_first_card is None:
            self.player_idx_first_card = player_idx
        self.cards_played.append(card)

    def legal_indices(self, hand) -> list[int]:
        """Indices of playable cards: must follow the led suit if the hand has it."""
        if not self.cards_played:
            return list(range(len(hand)))
        led_suit = self.cards_played[0].suit
        following = [i for i, card in enumerate(hand) if card.suit == led_suit]
        return following or list(range(len(hand)))

    def evaluate_round(self):
        """Scores the trick and returns the id of the winning player."""
        if not self.cards_played:
            raise ValueError("No cards have been played")

        led_suit = self.cards_played[0].suit
        trumps = [c for c in self.cards_played if c.is_trump(self.trump_suit)]
        candidates = trumps or [c for c in self.cards_played if c.suit == led_suit]
        winning_card = max(candidates, key=lambda c: c.rank.strength)

        # Cards are played in turn order, starting with the leader
        winner_offset = self.cards_played.index(winning_card)
        self.winner_idx = (self.player_idx_first_card + winner_offset) % len(
            self.cards_played
        )
        self.score = sum(c.rank.points for c in self.cards_played)
        return self.winner_idx


class Game:
    def __init__(self, players: list[Player], ui=None):
        self.players = players
        self.ui = ui
        self.set_players_ids()
        self.generate_teams()
        self.deck = Deck()
        self.current_player_index = 0
        self.rounds: list[Round] = []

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

    def get_team_of(self, player_id: int) -> Team:
        player = self.get_player_by_id(player_id)
        return next(team for team in self.teams if player in team.players)

    def loop(self):
        for _ in range(HAND_SIZE):
            round = Round(self.deck.trump.suit)
            for _ in range(len(self.players)):
                current_player = self.get_current_player()
                legal = round.legal_indices(current_player.hand)
                index = None
                if self.ui and current_player.type == PlayerType.HUMAN:
                    self.ui.show_table(self, round, current_player, legal)
                    index = self.ui.ask_card(current_player, legal)
                card = current_player.pick_card(index, legal)
                round.play_card(current_player.id, card)

                # Move to the next player
                self.current_player_index = (self.current_player_index + 1) % len(
                    self.players
                )
            self.current_player_index = round.evaluate_round()
            self.get_team_of(round.winner_idx).score += round.score
            if self.ui:
                self.ui.show_trick_result(self, round)
            self.rounds.append(round)
        if self.ui:
            self.ui.show_game_over(self)
