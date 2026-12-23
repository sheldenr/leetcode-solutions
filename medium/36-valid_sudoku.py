class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        """
        instead of doing three passes for each col, row and boxes, have one check for each cell with a seen set of row, col and box

        if . then skip, else add to seen sets
        if not . then compare first and if already in seen then ret false
        """

        col_seen = [set() for _ in range(9)]
        row_seen = [set() for _ in range(9)]
        box_seen = [set() for _ in range(9)]

        for r in range(len(board)):
            for c in range(len(board[0])):
                box_index = 3 * (r // 3) + (c // 3)

                if board[r][c] != ".":
                    if board[r][c] in col_seen[c]:
                        return False
                    else:
                        col_seen[c].add(board[r][c])

                    if board[r][c] in row_seen[r]:
                        return False
                    else:
                        row_seen[r].add(board[r][c])
                    
                    if board[r][c] in box_seen[box_index]:
                        return False
                    else:
                        box_seen[box_index].add(board[r][c])

        return True
