row3 = [1, 2, 3]
row2 = [4, 5, 6] 
row1 = [7, 8, 9]
# Each list represents a row on the Tic-Tac-Toe board. Orientation of rows made to match the numpad
# row1 is the bottom row, row2 is the middle, row3 is the top.
print('Table Positions   Table Pattern')
print(f"{row1[0]}|{row1[1]}|{row1[2]}                 _|_|_")
print(f"{row2[0]}|{row2[1]}|{row2[2]}                 _|_|_")
print(f"{row3[0]}|{row3[1]}|{row3[2]}                  | | ")
# To show the Table position and Table pattern for better understanding

dow3 = [' ',' ',' ']
dow2 = ['_','_','_']
dow1 = ['_','_','_']
# Changed the display board to overlay on the actual board with numbers

def display():         # Display changed to remove the list as it looked too cluterred
    print(f"{dow1[0]}|{dow1[1]}|{dow1[2]}")
    print(f"{dow2[0]}|{dow2[1]}|{dow2[2]}")
    print(f"{dow3[0]}|{dow3[1]}|{dow3[2]}")

def checking():         # Checking function moved up before player_input() to check the winner after each move
    checklist = [
        [1,2,3],[4,5,6],[7,8,9],
        [1,5,9],[1,4,7],[2,5,8],
        [3,6,9],[3,5,7]
    ]
    # Check for A win
    for element in checklist:  # Made the code more cleaner
        if all(item in A for item in element):
            print("A is winner")
            return True
    # Check for B win
    for element in checklist:
        if all(item in B for item in element):
            print("B is winner")
            return True
    return False
# Previously used the subset method to check if all items in each element (converted to a set) are present in A/B (i.e., if the list is a subset of A).
# checking() now uses For loop method - to check if each item in element (list) of checklist are present in A/B.
# Previous code for subset method: " if any(set(element).issubset(A) for element in checklist):".

A = [] # Lists to store the numbers chosen by Player A.
B = [] # Lists to store the numbers chosen by Player B.

def player_input():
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
    if checking():  # Checks if Player A won
        return True # To exit player_input() function with Value as True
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
    if checking(): # Checks if Player B won
        return True # To exit player_input() function with Value as True
    return False # for game to continue making player_input() as False:

# Main Game Loop
for _ in range(4):  # Max 4 rounds (since each round has 2 moves, covers 8 out of 9 cells)
    if player_input():
        break # if player_input() is True it will break the loop (Game Over)
    if (len(A) + len(B)) == 8:
        print(f'Its a draw')
        break # If 8 moves have been made then also break the loop (Game over).
