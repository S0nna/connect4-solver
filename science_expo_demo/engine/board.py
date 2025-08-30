import numpy as np

board = np.array([      
              [0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0],
              ])

def placePiece(col, turn):
    col -= 1
    column = board[:, col]

    zero_indices = np.where(column == 0)[0]
    if len(zero_indices) == 0:
        print("Column is full!")
        return 
    
    row_to_place = zero_indices[-1]
    board[row_to_place, col] = turn

def checkIfFullCol(col):
    col -= 1
    column = board[:, col]

    zero_indices = np.where(column == 0)[0]
    if len(zero_indices) == 0:
        return True
    else:
        return False