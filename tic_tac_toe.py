#!/usr/bin/env python3
"""
Terminal-based Tic-Tac-Toe game for two players.
"""

def print_board(board):
    """Display the current game board."""
    print("\n")
    for i in range(3):
        print(f"  {board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i < 2:
            print(" -----------")
    print("\n")


def print_positions():
    """Display position numbers for reference."""
    print("\nPosition numbers:")
    print("  1 | 2 | 3")
    print(" -----------")
    print("  4 | 5 | 6")
    print(" -----------")
    print("  7 | 8 | 9")
    print("\n")


def is_winner(board, player):
    """Check if the given player has won."""
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    
    if all(board[i][2-i] == player for i in range(3)):
        return True
    
    return False


def is_board_full(board):
    """Check if the board is full (draw condition)."""
    return all(cell != " " for row in board for cell in row)


def get_empty_positions(board):
    """Return list of empty position numbers (1-9)."""
    positions = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                positions.append(i * 3 + j + 1)
    return positions


def position_to_coordinates(position):
    """Convert position number (1-9) to row, col coordinates."""
    position = int(position)
    if position < 1 or position > 9:
        raise ValueError("Position must be between 1 and 9")
    position -= 1
    return position // 3, position % 3


def play_game():
    """Main game loop."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("=" * 30)
    print("   Welcome to Tic-Tac-Toe!")
    print("=" * 30)
    print_positions()
    
    while True:
        print_board(board)
        print(f"Player {current_player}'s turn")
        
        while True:
            try:
                position = input("Enter position (1-9): ").strip()
                
                if not position:
                    print("Please enter a position.")
                    continue
                
                row, col = position_to_coordinates(position)
                
                if board[row][col] != " ":
                    print("That position is already taken! Try again.")
                    continue
                
                board[row][col] = current_player
                break
                
            except ValueError:
                print("Invalid input! Please enter a number between 1 and 9.")
        
        # Check for winner
        if is_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins!")
            break
        
        # Check for draw
        if is_board_full(board):
            print_board(board)
            print("It's a draw!")
            break
        
        # Switch player
        current_player = "O" if current_player == "X" else "X"
    
    # Ask to play again
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again in ["yes", "y"]:
            play_game()
            break
        elif play_again in ["no", "n"]:
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    play_game()
