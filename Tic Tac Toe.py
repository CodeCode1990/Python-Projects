row3 = [1, 2, 3]
row2 = [4, 5, 6] 
row1 = [7, 8, 9]
# Each list represents a row on the Tic-Tac-Toe board.
# row1 is the bottom row, row2 is the middle, row3 is the top.


def display():
    print(row1)
    print(row2)
    print(row3)
# Prints the current board state from bottom (row1) to top (row3).


A = []
B = []
# Lists to store the numbers chosen by Player A and Player B.
def player_input():
    while True:   # While loop used such that the loop breaks only if player choose a correct number else it asks the player again.
        X = int(input("Player A choose a number for X: "))
        if X in row1 and X not in A and X not in B: # Checks if X is not in list A or B.
            indexed = row1.index(X)
            row1[indexed] = 'X'
            break
        elif X in row2 and X not in A and X not in B:
            indexed = row2.index(X)
            row2[indexed] = 'X'
            break
        elif X in row3 and X not in A and X not in B:
            indexed = row3.index(X)
            row3[indexed] = 'X'
            break
        else:
            print("Choose a number again")
    A.append(X) # Appends the list of player which will be checked to see if there is a winner.
   while True:
        Y = int(input("Player B choose a number for O: "))
        if Y in row1 and Y not in A and Y not in B: # Checks if Y is not in list A or B.
            indexed = row1.index(Y)
            row1[indexed] = 'O'
            break
        elif Y in row2 and Y not in A and Y not in B:
            indexed = row2.index(Y)
            row2[indexed] = 'O'
            break
        elif Y in row3 and Y not in A and Y not in B:
            indexed = row3.index(Y)
            row3[indexed] = 'O'
            break
        else:
            print("Choose a number again")
    B.append(Y) 

def checking():
    checklist = [
        [1,2,3],[4,5,6],[7,8,9],
        [1,5,9],[1,4,7],[2,5,8],
        [3,6,9],[3,5,7]
    ]
    # Game winning combinations
    if any(set(element).issubset(A) for element in checklist): # checks if each number in element(list) in checklist are present in A
        print("A is winner")
        return True # if all items in element(list) is found in A break the checking loop. Return True will help to break the loop in Main Game loop
    elif any(set(element).issubset(B) for element in checklist):
        print("B is winner")
        return True
    return False 
# Used the subset method to check if all items in each element (converted to a set) are present in A/B (i.e., if the list is a subset of A)
# Previously used logic of extracting each item from element(list) in checklist and see if its present in items of A but ran into trouble so changed the code using subset method.
# Solution found you can use in line 56 and 59 with previous logic(not subset method)--- if any(all(items in A for items in  element) for element in checklist):


# Main Game Loop
for _ in range(4):  # Max 4 rounds (since each round has 2 moves, covers 8 out of 9 cells)
    player_input()
    display()
    if checking():
        break
    if (len(A) + len(B)) ==8:
        print(f'Its a draw')
