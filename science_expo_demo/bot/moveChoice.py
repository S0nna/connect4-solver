import random as rand

from engine.gameHelper import findWinningPlace, checkLine
from engine.board import placePiece, checkIfFullCol, board

fullCols = []

def getRandomMoveNotInFullCol():
    while True:
        move = rand.randint(1, 7)
        if move not in fullCols:
            return move

def makeMove():
    blockingMove = findWinningPlace(board, 1)
    winningMove = findWinningPlace(board, 2)

    if winningMove != None:
        print("move is WINNING")
        _, col = winningMove  # unpack row and column, discard row
        move = col + 1  # add 1 if your placePiece uses 1-based indexing for columns

    elif blockingMove != None:
        print("move is BLOCKING")
        _, col = blockingMove  # unpack row and column, discard row
        move = col + 1  # add 1 if your placePiece uses 1-based indexing for columns

    else:
        print("move is RANDOM")
        move = getRandomMoveNotInFullCol()

    if checkIfFullCol(move):
        fullCols.append(move)
    
    placePiece(move, 2)

