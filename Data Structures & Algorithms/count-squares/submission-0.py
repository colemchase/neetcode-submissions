class CountSquares:

    def __init__(self):
        self.points = Counter()
        

    def add(self, point: List[int]) -> None:
        if (point[0], point[1]) not in self.points:
            self.points[(point[0], point[1])] = 0
        self.points[(point[0], point[1])] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        for p in self.points:
            x, y = point[0], point[1]
            if p != (x, y):
                diffx = abs(x-p[0])
                diffy = abs(y-p[1])
                if diffx == diffy: # valid diagonal, now finx adjacent
                    adj1 = (p[0], y)
                    adj2 = (x, p[1])
                    if adj1 in self.points and adj2 in self.points:
                        res += self.points[adj1] * self.points[adj2] * self.points[p]

        return res

