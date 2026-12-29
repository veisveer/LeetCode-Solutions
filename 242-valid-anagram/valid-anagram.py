class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        for s_char in s:
            if s_char in t:
                index = t.index(s_char)
                t = t[0: index] + t[index + 1:]
            else:
                return False
        return not len(t)
            