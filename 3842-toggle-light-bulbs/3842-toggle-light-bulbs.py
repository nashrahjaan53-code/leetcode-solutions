class Solution(object):
    def toggleLightBulbs(self, bulbs):
        on = [False] * 101
        for b in bulbs:
           on[b] = not on[b]
        return [i for i in range(1,101) if on [i]]
        