## AI GEN

import sys

from src.consts import HAND_SIZE, Suit
from src.player import Player, PlayerType

WIDTH = 46
RED = "\033[31m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

# Seats are laid out in play order, counter-clockwise: 0 bottom, 1 right, 2 top, 3 left
BOTTOM, RIGHT, TOP, LEFT = 0, 1, 2, 3


class CLI:
    def __init__(self, color: bool | None = None):
        self.color = sys.stdout.isatty() if color is None else color

    def _style(self, text: str, *codes: str) -> str:
        if not self.color or not codes:
            return text
        return "".join(codes) + text + RESET

    def _card(self, card) -> tuple[str, str]:
        """Returns (plain, styled) so padding can be computed on the plain text."""
        plain = repr(card)
        red = card.suit in (Suit.HEARTS, Suit.DIAMONDS)
        return plain, self._style(plain, RED if red else "")

    def _fit(self, plain: str, styled: str, width: int, align: str) -> str:
        gap = max(width - len(plain), 0)
        if align == "center":
            return " " * (gap // 2) + styled + " " * (gap - gap // 2)
        if align == "right":
            return " " * gap + styled
        return styled + " " * gap

    def _label(self, game, player: Player, round) -> tuple[str, str]:
        plain = f"{player.id + 1}:{player.name}"
        if player.type == PlayerType.HUMAN:
            plain += " (you)"
        if round.player_idx_first_card == player.id:
            plain += " ▶"
        styled = self._style(plain, BOLD) if player.type == PlayerType.HUMAN else plain
        return plain, styled

    def _played_card(self, round, seat: int) -> tuple[str, str]:
        if round.player_idx_first_card is not None:
            offset = (seat - round.player_idx_first_card) % 4
            if offset < len(round.cards_played):
                return self._card(round.cards_played[offset])
        return "--", self._style("--", DIM)

    def render_table(self, game, round) -> str:
        def label(seat):
            return self._label(game, game.get_player_by_id(seat), round)

        def row(seat, align, width=WIDTH):
            return self._fit(*label(seat), width, align)

        def card_row(seat, align, width=WIDTH):
            return self._fit(*self._played_card(round, seat), width, align)

        half = WIDTH // 2
        trump = game.get_trump_suit()
        trump_plain = f"Trump: {trump}"
        trump_styled = "Trump: " + self._card_suit(trump)
        team_a, team_b = game.teams
        score = f"Team 1&3: {team_a.score:>3}   Team 2&4: {team_b.score:>3}"
        trick = f"Trick {len(game.rounds) + 1}/{HAND_SIZE}"

        lines = [
            "┌" + "─" * (WIDTH + 2) + "┐",
            self._box(
                self._fit(
                    trick + "   " + trump_plain,
                    trick + "   " + trump_styled,
                    WIDTH,
                    "center",
                )
            ),
            self._box(self._fit(score, score, WIDTH, "center")),
            "├" + "─" * (WIDTH + 2) + "┤",
            self._box(row(TOP, "center")),
            self._box(card_row(TOP, "center")),
            self._box(row(LEFT, "left", half) + row(RIGHT, "right", half)),
            self._box(card_row(LEFT, "left", half) + card_row(RIGHT, "right", half)),
            self._box(card_row(BOTTOM, "center")),
            self._box(row(BOTTOM, "center")),
            "└" + "─" * (WIDTH + 2) + "┘",
        ]
        return "\n".join(lines)

    def _box(self, content: str) -> str:
        return f"│ {content} │"

    def _card_suit(self, suit) -> str:
        red = suit in (Suit.HEARTS, Suit.DIAMONDS)
        return self._style(str(suit), RED if red else "")

    def render_hand(self, player: Player, legal: list[int] | None = None) -> str:
        if legal is None:
            legal = list(range(len(player.hand)))
        indexes, cards = [], []
        for i, card in enumerate(player.hand):
            plain, styled = self._card(card)
            if i in legal:
                indexes.append(self._fit(f"[{i}]", self._style(f"[{i}]", DIM), 5, "left"))
            else:
                indexes.append(" " * 5)
                styled = self._style(plain, DIM)
            cards.append(self._fit(plain, styled, 5, "left"))
        return "Your hand:\n  " + "".join(indexes) + "\n  " + "".join(cards)

    def show_table(
        self, game, round, player: Player | None = None, legal: list[int] | None = None
    ):
        print()
        print(self.render_table(game, round))
        if player is not None:
            print(self.render_hand(player, legal))

    def ask_card(self, player: Player, legal: list[int]) -> int:
        while True:
            raw = input(f"{player.name}, pick a card index > ").strip()
            if raw.isdigit() and int(raw) in legal:
                return int(raw)
            if len(legal) < len(player.hand):
                print(f"You must follow suit. Choose one of: {legal}")
            else:
                print(f"Choose one of: {legal}")

    def show_trick_result(self, game, round):
        self.show_table(game, round)
        winner = game.get_player_by_id(round.winner_idx)
        print(f"{winner.name} wins the trick (+{round.score} points)")
        if any(p.type == PlayerType.HUMAN for p in game.players):
            input("Press Enter to continue...")

    def show_game_over(self, game):
        print()
        for i, team in enumerate(game.teams):
            names = " & ".join(p.name for p in team.players)
            print(f"Team {i + 1} ({names}): {team.score} points")
        a, b = (t.score for t in game.teams)
        if a == b:
            print("It's a draw!")
        else:
            print(f"Team {1 if a > b else 2} wins!")
