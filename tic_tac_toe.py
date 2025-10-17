#!/usr/bin/env python3
"""
Tic-Tac-Toe Game (X and O)
A complete implementation of the classic Tic-Tac-Toe game for two players.
"""


class TicTacToe:
    def __init__(self):
        """Initialize the game with an empty 3x3 board."""
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False
    
    def display_board(self):
        """Display the current state of the board."""
        print("\n")
        print("     1   2   3")
        print("   +---+---+---+")
        for i in range(3):
            print(f" {i+1} | {self.board[i][0]} | {self.board[i][1]} | {self.board[i][2]} |")
            print("   +---+---+---+")
        print()
    
    def make_move(self, row, col):
        """
        Make a move on the board.
        
        Args:
            row: Row number (0-2)
            col: Column number (0-2)
            
        Returns:
            True if move was successful, False otherwise
        """
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid position! Please choose row and column between 1 and 3.")
            return False
        
        if self.board[row][col] != ' ':
            print("That position is already taken! Choose another.")
            return False
        
        self.board[row][col] = self.current_player
        return True
    
    def check_winner(self):
        """
        Check if there's a winner or if the game is a draw.
        
        Returns:
            'X' if X wins, 'O' if O wins, 'Draw' if it's a draw, None if game continues
        """
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != ' ':
                return row[0]
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != ' ':
                return self.board[0][col]
        
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return self.board[0][0]
        
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return self.board[0][2]
        
        # Check for draw (board is full)
        if all(self.board[i][j] != ' ' for i in range(3) for j in range(3)):
            return 'Draw'
        
        return None
    
    def switch_player(self):
        """Switch between X and O players."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def play(self):
        """Main game loop."""
        print("=" * 40)
        print("  Welcome to Tic-Tac-Toe (X and O)!")
        print("=" * 40)
        print("\nHow to play:")
        print("- Enter row and column numbers (1-3)")
        print("- Player X goes first")
        print("- Get 3 in a row to win!")
        
        while not self.game_over:
            self.display_board()
            print(f"Player {self.current_player}'s turn")
            
            try:
                row = int(input("Enter row (1-3): ")) - 1
                col = int(input("Enter column (1-3): ")) - 1
                
                if self.make_move(row, col):
                    result = self.check_winner()
                    
                    if result:
                        self.display_board()
                        if result == 'Draw':
                            print("🤝 It's a draw! Well played!")
                        else:
                            print(f"🎉 Player {result} wins! Congratulations!")
                        self.game_over = True
                        self.winner = result
                    else:
                        self.switch_player()
                        
            except (ValueError, IndexError):
                print("Invalid input! Please enter numbers between 1 and 3.")
            except KeyboardInterrupt:
                print("\n\nGame interrupted. Thanks for playing!")
                break
        
        print("\nGame Over!")
        return self.winner


def main():
    """Main function to start the game."""
    while True:
        game = TicTacToe()
        game.play()
        
        play_again = input("\nWould you like to play again? (y/n): ").lower()
        if play_again != 'y':
            print("\nThanks for playing! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
