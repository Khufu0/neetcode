class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            s = set()
            for c in range(9):
                curr = board[r][c]
                if curr == ".":
                    continue
                if curr in s:
                    return False
                s.add(curr)

        for r in range(9):
            s = set()
            for c in range(9):
                curr = board[c][r]
                if curr == ".":
                    continue
                if curr in s:
                    return False
                s.add(curr)

        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen = set()
                for dr in range(3):
                    for dc in range(3):
                        curr = board[box_r + dr][box_c + dc]
                        if curr == ".":
                            continue
                        if curr in seen:
                            return False
                        seen.add(curr)
        return True