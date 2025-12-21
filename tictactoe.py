"""Gra w kółko i krzyżyk uruchamiana w konsoli.

Skrypt obsługuje dwójkę graczy, pozwala na podawanie współrzędnych
pól (wiersz, kolumna) i waliduje wprowadzone dane. Aby zakończyć
rozgrywkę przed czasem można wprowadzić znak ``q``.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Tuple

Board = List[List[str]]


@dataclass
class GameState:
    """Przechowuje aktualny stan gry.

    Atrybuty:
        board: Dwuwymiarowa tablica 3x3 zawierająca "X", "O" lub spację.
        current_player: Symbol gracza, który wykonuje ruch ("X" lub "O").
        move_count: Liczba wykonanych ruchów.
    """

    board: Board = field(default_factory=lambda: [[" " for _ in range(3)] for _ in range(3)])
    current_player: str = "X"
    move_count: int = 0

    def switch_player(self) -> None:
        """Zmienia aktywnego gracza."""

        self.current_player = "O" if self.current_player == "X" else "X"

    def place_mark(self, row: int, col: int) -> bool:
        """Ustawia znak gracza na planszy.

        Zwraca ``True`` gdy ruch jest poprawny i został wykonany.
        """

        if self.board[row][col] != " ":
            return False
        self.board[row][col] = self.current_player
        self.move_count += 1
        return True

    def winner(self) -> Optional[str]:
        """Sprawdza czy któryś z graczy wygrał."""

        lines: Iterable[Tuple[str, str, str]] = (
            # wiersze
            tuple(self.board[r][c] for c in range(3)) for r in range(3)
        )
        lines = (*lines, *(
            # kolumny
            tuple(self.board[r][c] for r in range(3)) for c in range(3)
        ))
        lines = (*lines, (
            # przekątne
            (self.board[i][i] for i in range(3)),
        ))
        lines = (*lines, (
            (self.board[i][2 - i] for i in range(3)),
        ))

        for line in lines:
            values = tuple(line)
            if values.count(values[0]) == 3 and values[0] != " ":
                return values[0]
        return None

    def is_full(self) -> bool:
        return self.move_count >= 9

    def reset(self) -> None:
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.move_count = 0


def print_board(board: Board) -> None:
    """Wyświetla planszę w konsoli."""

    print("  1   2   3")
    for idx, row in enumerate(board, start=1):
        row_display = " | ".join(row)
        print(f"{idx} {row_display}")
        if idx < 3:
            print(" ---+---+---")


def ask_for_move(player: str) -> Optional[Tuple[int, int]]:
    """Prosi gracza o wprowadzenie ruchu.

    Zwraca ``None`` gdy użytkownik poda "q".
    """

    user_input = input(f"Gracz {player}, podaj ruch (wiersz kolumna) lub 'q' aby zakończyć: ").strip()
    if user_input.lower() == "q":
        return None

    parts = user_input.split()
    if len(parts) != 2 or not all(part.isdigit() for part in parts):
        print("Niepoprawny format. Użyj dwóch liczb oddzielonych spacją, np. '1 3'.")
        return ask_for_move(player)

    row, col = (int(value) - 1 for value in parts)
    if not (0 <= row < 3 and 0 <= col < 3):
        print("Współrzędne muszą zawierać się w zakresie 1-3.")
        return ask_for_move(player)

    return row, col


def play_game() -> None:
    """Uruchamia rozgrywkę."""

    state = GameState()
    while True:
        print_board(state.board)
        move = ask_for_move(state.current_player)
        if move is None:
            print("Koniec gry. Do zobaczenia!")
            break

        row, col = move
        if not state.place_mark(row, col):
            print("To pole jest już zajęte. Spróbuj ponownie.")
            continue

        winner = state.winner()
        if winner:
            print_board(state.board)
            print(f"Gracz {winner} wygrywa! Gratulacje!")
            break

        if state.is_full():
            print_board(state.board)
            print("Remis! Plansza jest pełna.")
            break

        state.switch_player()


if __name__ == "__main__":
    play_game()
