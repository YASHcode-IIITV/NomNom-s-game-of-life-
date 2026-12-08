import numpy as np 
class Grid:
    def __init__(self , rows , cols):
        self.rows = rows 
        self.cols = cols 
        self.cells = np.zeros(
            (rows,cols),
            dtype=np.uint8 
        )

    def set_cell(self,row,col,state):
        if state not in (0,1):
            raise ValueError("Cell state must be 0 or 1")
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.cells[row, col] = state

    def get_cell(self, row , col):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return int(self.cells[row,col])
        raise IndexError("Cell coordinates outside the grid")
    
    def clear(self):
        self.cells.fill(0)

    def get_population(self):
        return int(np.sum(self.cells))

