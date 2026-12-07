class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        #we need to check for uniqueness in 3 dimensions, in a row a column and in a 3x3 grid. The data structure we'll use is a defaultdict(set) (a hashmap of either row,col or r//3,c//3 as key and a set as the value),we'll iterate across every element of the 9x9 board, if its "." we skip(problem says only filled cells need to be evaluated) then we check for uniqueness in 3 hashsets, the one for the row rows[r], one ofr column cols[c] and one for the grid, for which we take the key as a tuple of r//3,c//3(minimizing the 9x9 board to a 3x3 of grids) if the val passes the check, we add to all three sets, if it doesnt then we immediately return False
        rows=defaultdict(set)
        cols=defaultdict(set)
        box=defaultdict(set)
        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val==".":
                    continue
                if val not in rows[r] and val not in cols[c] and val not in box[(r//3,c//3)]:
                    rows[r].add(val)
                    cols[c].add(val)
                    box[(r//3,c//3)].add(val)
                else:
                    return False
        return True                
