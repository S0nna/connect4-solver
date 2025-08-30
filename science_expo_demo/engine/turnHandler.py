from engine.board import placePiece, board
from engine.gameHelper import checkLine
from bot.moveChoice import makeMove

import random as rand

turn = False

def playerTurn():
    global turn
    print(board)

    if checkLine(board, 4) == True:
        print("Player " + str(int(not turn)+1) + " has won!")
        quit()
    else:
        col = int(input("Which column would you like to play in?"))
    
        placePiece(col, int(turn) + 1)
        turn = not turn

def botTurn():
    global turn
    if checkLine(board, 4) == True:
        print("Player " + str(int(not turn)+1) + " has won!")
        quit()
    else:
        makeMove()
        turn = not turn