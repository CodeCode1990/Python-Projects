
Python project 1 - Tic Tac Toe
# Tic-Tac-Toe Python Console Game

## Overview
This repository contains a Python implementation of the classic **Tic-Tac-Toe** game, designed for two players in the console. 
It’s written in Python and lets two players take turns choosing numbers to place their X or O on the board
I made a project in Python where I learned about data types, how to control the program’s flow, fix errors, and make my code better. The final version checks if the input is correct, can tell who wins, and knows when the game is a draw.

## Features
- 🧑‍🤝‍🧑 Two-player turn-based gameplay
- ✅ Input from payer is validated to prevent invalid or duplicate moves
- 🏆 Automatic win detection for both players
- 🤝 If no winner is found then its declared as Draw 
- 📋 Display's board after each round

## How does it work?
- 🔢 The game shows a board with numbers from 1 to 9.
- 🙋‍♀️ Player A goes first and picks a number to place an 'X'.
- 🙋‍♂️ Player B then picks a number to place an 'O'.
- 🤼‍♀️ The game keeps going until someone wins or 4 rounds have been completed without a declared winner (which means it’s a draw).
- The board updates after every round so you can see what’s happening.

## Why did I make this?

I made this project to practice and learn Python (as a part of first project for my Python Certification).
I have updated the code as I came across new findings and new features.
At first, my code was pretty basic and had some problems, like letting players pick the same number twice or not checking for a draw. As I kept working on it, I learned how to:
- Use loops to avoid repeating myself
- Check if a move is valid before letting a player go
- Keep track of all the moves each player made
- Figure out if someone has won or if the game is a draw

## What does it look like?
When you start, you’ll see something like this:  
Player A choose a number for X: 5  
Player B choose a number for O: 1  
...  
Player A is the winner!

-----------

## My Learning and Adaptation Process

### 1. Initial Approach
I began with basic Python code that allowed two players to input their moves. Early versions had minimal error checking, and the game logic was handled with repeated function calls and simple `if-else` statements. This helped me understand Python's core data structures (lists, sets) and user input handling.

### 2. Troubleshooting and Iteration
Through testing, I encountered several issues:
- Players could select already-taken numbers.
- The code would not properly check for a draw.
- There was repetitive code for each turn, making the script harder to maintain.
I sought feedback and experimented with different logical structures, such as using loops for repeated actions and sets for tracking player moves.

### 3. Refactoring and Improvements
To address these issues, I:
- Introduced **loops** to eliminate repetitive code and streamline turn-taking.
- Used **lists and sets** to track each player's moves and prevent duplicate selections.
- Added **input validation** to handle non-integer and out-of-range inputs.
- Developed a **win-checking function** using all possible winning combinations.
- Implemented **draw detection** by counting total moves and checking board state after each turn.

### 4. Final Version
The final code uses a main game loop to alternate turns, checks for a win after every move, and declares a draw if all cells are filled with no winner. This structure is clear, modular, and easy to extend or modify.

## How do you play it?
1. Make sure you have Python 3 installed on your computer.
2. Download this code or copy it from a file called [tic_tac_toe_update(V-1.2).py](tic_tac_toe_update(V-1.2).py)
3. Open your terminal or command prompt.
4. Go to the folder where you saved the file.
5. Run this command:
6. Follow the instructions on the screen to play!

## What did I learn?
- How to use lists and loops in Python
- How to check if a player has won
- How to handle errors and make sure the game doesn’t crash if someone enters something wrong
- How to make the code easier to read and use

-----------

# 📝 GitHub README Updates
### What's New
### 1. Board Orientation Updated (V.1.1) :
- row1, row2, row3: Track the underlying game state (numbers or X/O).
- dow1, dow2, dow3: Display overlays for a cleaner, user-friendly board.
### 2. Improved Display (V.1.1) :
- The display() function now shows only the game board, making the output uncluttered and easy to read.
- Initial board positions and pattern are displayed at the start for player reference.
### 3. Win Checking After Every Move (V.1.1):
- The checking() function is called after each move to determine if there's a winner.
- The game stops immediately when a win is detected. Previously both players had to complete their turns to declare the winner.
### 4. Replay Option: (V.1.2)
- Play Again Prompt: After each game, players are asked if they want to play again, allowing for multiple consecutive games without restarting the script.

After each game, players are asked if they want to play again, allowing for multiple consecutive games without restarting the script 

# 🕹 Game-play  
1. Review the board mapping:
  - The board positions are displayed to match the numpad layout.
2. Players take turns entering numbers (1-9):
  - Only unused numbers are accepted.
  - Player A is 'X', Player B is 'O'.
3. The board updates after each move.
4. The game announces a winner or a draw.

-----------

If you have any ideas for making it better or want to try adding new features, feel free to fork this project or send me suggestions!
