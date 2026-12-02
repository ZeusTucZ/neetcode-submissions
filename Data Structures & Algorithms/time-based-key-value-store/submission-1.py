class TimeMap:

    def __init__(self):
        self.res = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.res:
            self.res[key].append([value, timestamp])
        else:
            self.res[key] = [[value, timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.res:
            return ""

        l = 0
        r = len(self.res[key]) - 1
        index = -1
        while l <= r:
            m = (l + r) // 2

            fm = self.res[key][m][1]

            if timestamp >= fm:
                index = m
                l = m + 1
            else:
                r = m - 1

        if index == -1:
            return ""
        
        return self.res[key][index][0]
