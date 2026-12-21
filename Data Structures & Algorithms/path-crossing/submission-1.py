class Solution:
    def isPathCrossing(self, path: str) -> bool:
        x, y = 0, 0
        visted = {(0, 0)}

        for di in path:
            if di == "W":
                x = x + 1
            elif di == "E":
                x = x - 1
            elif di == "N":
                y = y + 1
            elif di == "S":
                y = y - 1
            if (x, y) in visted:
                return True
            visted.add((x, y))

        return False
