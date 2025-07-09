row3 = [1, 2, 3]
row2 = [4, 5, 6]
row1 = [7, 8, 9]

def display():
    print(row1)
    print(row2)
    print(row3)

A = []
B = []

def player_input():
    while True:
        X = int(input("Player A choose a number for X: "))
        if X in row1 and X not in A and X not in B:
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
    A.append(X)

    while True:
        Y = int(input("Player B choose a number for O: "))
        if Y in row1 and Y not in A and Y not in B:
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
    if any(set(element).issubset(A) for element in checklist):
        print("A is winner")
        return True
    elif any(set(element).issubset(B) for element in checklist):
        print("B is winner")
        return True
    return False

# Main Game Loop
for _ in range(4):  # Max 5 rounds (since each round has 2 moves, covers all 9 cells)
    player_input()
    display()
    if checking():
        break
    if (len(A) + len(B)) ==8:
        print(f'Its a draw')