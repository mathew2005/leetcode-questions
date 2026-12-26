class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hold = [0] * 100
        for bulb in bulbs:
            if hold[bulb - 1]:
                hold[bulb-1]=0
            else:
                hold[bulb - 1] = 1
        
        res = []
        for i in range(len(hold)):
            if hold[i]:
                res.append(i+1)

        return res
