class Solution:
    def matchReplacement(self, s, sub, mappings):
        allowed = {}
        for c in set(sub):
            allowed[c] = {c}
        for old, new in mappings:
            if old not in allowed:
                allowed[old] = {old}
            allowed[old].add(new)
        
        m = len(sub)
        n = len(s)
        for i in range(n - m + 1):
            if all(s[i + j] in allowed.get(sub[j], {sub[j]}) for j in range(m)):
                return True
        return False







        