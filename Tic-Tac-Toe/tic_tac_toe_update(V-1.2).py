def play_again():
     """
    Main function to run and replay the Tic-Tac-Toe game.
    This function initializes the game board, handles player turns,
    checks for winners or draws, and allows players to replay the game.
    """
    game_on = 'Y'    
    while game_on == 'Y':
        print(f'Good luck !')
        row3 = [1, 2, 3]
        row2 = [4, 5, 6]
        row1 = [7, 8, 9]      # Initialize the board with positions 1-9, matching numpad layout
        print('Table Positions   Table Pattern')
        print(f"{row1[0]}|{row1[1]}|{row1[2]}                 _|_|_")
        print(f"{row2[0]}|{row2[1]}|{row2[2]}                 _|_|_")
        print(f"{row3[0]}|{row3[1]}|{row3[2]}                  | | ")
       
        dow3 = [' ',' ',' ']
        dow2 = ['_','_','_']
        dow1 = ['_','_','_']    # Changed the display board to overlay on the actual board with numbers
        
        def display(): 
            """
            Prints the current state of the game board using overlay arrays.
            """
            print(f"{dow1[0]}|{dow1[1]}|{dow1[2]}")
            print(f"{dow2[0]}|{dow2[1]}|{dow2[2]}")
            print(f"{dow3[0]}|{dow3[1]}|{dow3[2]}")
        # Display changed to remove the list as it looked too cluterred
        
        def checking():
            """
            Checks if either player has won the game.
            Returns:
                True if a player wins, otherwise False.
            """
            checklist = [
                [1,2,3],[4,5,6],[7,8,9],
                [1,5,9],[1,4,7],[2,5,8],
                [3,6,9],[3,5,7]
            ]
            # Check for A win
            for element in checklist:
                if all(item in A for item in element):
                    print("A is winner")
                    return True
            # Check for B win
            for element in checklist:
                if all(item in B for item in element):
                    print("B is winner")
                    return True
            return False
        # code_update_V.1.1: checking function moved up to check the winner after each move
        
        A = []
        B = []
        # Lists to store moves of Player A and Player B
        
        def player_input():
            """
            Handles input and move validation for both players.
            Returns:
                True if a player wins after their move, otherwise False.
            """
            while True:
                X = input("Player A choose a number for X: ")
                if X.isdigit() == False:
                    print(f'This is not a digit')
                    continue
                X = int(X)    
                if X in row1 and X not in A and X not in B:
                    indexed = row1.index(X)
                    row1[indexed] = 'X'
                    dow1[indexed] = 'X'
                    break
                elif X in row2 and X not in A and X not in B:
                    indexed = row2.index(X)
                    row2[indexed] = 'X'
                    dow2[indexed] = 'X'
                    break
                elif X in row3 and X not in A and X not in B:
                    indexed = row3.index(X)
                    row3[indexed] = 'X'
                    dow3[indexed] = 'X'
                    break
                else:
                    print("Choose a number again")
            A.append(X)
            display()   # Showing board after player A's  turn.
            if checking():
                return True
            while True:
                Y = input("Player B choose a number for O: ")
                if Y.isdigit() == False:
                    print(f'This is not a digit')
                    continue
                Y = int(Y)
                if Y in row1 and Y not in A and Y not in B:
                    indexed = row1.index(Y)
                    row1[indexed] = 'O'
                    dow1[indexed] = 'O'
                    break
                elif Y in row2 and Y not in A and Y not in B:
                    indexed = row2.index(Y)
                    row2[indexed] = 'O'
                    dow2[indexed] = 'O'
                    break
                elif Y in row3 and Y not in A and Y not in B:
                    indexed = row3.index(Y)
                    row3[indexed] = 'O'
                    dow3[indexed] = 'O'
                    break
                else:
                    print("Choose a number again")
            B.append(Y)
            display() # Showing initial board or after player B's turn.
            if checking():
                return True
            return False
        
        # Main Game Loop
        for _ in range(4):  # Max 4 rounds (since each round has 2 moves, covers 8 out of 9 cells)
            if player_input():
                break
            if (len(A) + len(B)) == 8:
                print(f'Its a draw')
                break
         
         # Prompt to play again
        game_on = input(f"Do you wish to play again? \n For Yes- 'Y'\n For No - 'N'").upper()
        while game_on not in ['Y', 'N']:
            game_on = input("Invalid input. Please enter 'Y' or 'N': ").upper()
    print("Thanks for playing!")

play_again()
