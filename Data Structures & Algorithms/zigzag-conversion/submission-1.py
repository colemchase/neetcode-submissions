class Solution:
    def convert(self, s: str, numRows: int) -> str:
        
        grid = ["" for _ in range(numRows)]

        def diag(i, row):
            while i < len(s) and row > 0:
                grid[row] += s[i]
                i+=1
                row-=1
            
            if i < len(s):
                down(i, 0)

        def down(i, row):
            while i < len(s) and row < numRows:
                grid[row] += s[i]
                i+=1
                row+=1
            
            if i < len(s):
                diag(i, row-2)
        
        down(0, 0)

        res = "".join(grid)

        return res