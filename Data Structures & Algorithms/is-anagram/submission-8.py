class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_set = {}
        for char in s:
            s_set[char] = s_set.get(char, 0) + 1

        for char in t:
            if char in s_set and s_set[char] > 0:
                s_set[char] = s_set.get(char, 0) - 1
            else:
                return False
        return True
        