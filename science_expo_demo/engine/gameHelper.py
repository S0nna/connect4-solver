import numpy as np

def checkLine(board, num):
    rows, cols = board.shape
    
    def checkDirection(r_start, c_start, dr, dc):
        # Traverse while inside bounds
        count = 0
        last_val = None
        r, c = r_start, c_start
        
        while 0 <= r < rows and 0 <= c < cols:
            val = board[r, c]
            if val != 0 and val == last_val:
                count += 1
            else:
                count = 1
                last_val = val
            if count == num:
                return True
            r += dr
            c += dc
        return False
    
    # Check rows
    for r in range(rows):
        if checkDirection(r, 0, 0, 1):
            return True
    
    # Check columns
    for c in range(cols):
        if checkDirection(0, c, 1, 0):
            return True
    
    # Check diagonals (top-left to bottom-right)
    for r in range(rows):
        if checkDirection(r, 0, 1, 1):
            return True
    for c in range(1, cols):
        if checkDirection(0, c, 1, 1):
            return True
    
    # Check diagonals (top-right to bottom-left)
    for r in range(rows):
        if checkDirection(r, cols - 1, 1, -1):
            return True
    for c in range(cols - 1):
        if checkDirection(0, c, 1, -1):
            return True
    
    return False

def findWinningPlace(board, piece):
    rows, cols = board.shape
    directions = [(0,1), (1,0), (1,1), (1,-1)]

    for c in range(cols):
        # Find the lowest empty row in this column
        column = board[:, c]
        zero_indices = np.where(column == 0)[0]
        if zero_indices.size == 0:
            continue  # column full
        r = zero_indices[-1]  # lowest empty row

        # Temporarily place the piece
        board[r, c] = piece
        # Check if this move creates a win for 'piece'
        if checkLine(board, 4):
            board[r, c] = 0  # Undo move
            return (r, c)
        board[r, c] = 0  # Undo move

    return None

