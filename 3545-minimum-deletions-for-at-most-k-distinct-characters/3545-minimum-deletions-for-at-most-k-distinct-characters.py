class Solution(object):
    def minDeletion(self, s, k):
        freq = [0] * 26
        for c in s:
            freq[ord(c) - ord('a')] += 1
        freq = [f for f in freq if f > 0]
        if len(freq) <= k:
            return 0
        freq.sort()
        # Delete the smallest frequencies until we have k left
        return sum(freq[:len(freq) - k])
        
       
        
      
        