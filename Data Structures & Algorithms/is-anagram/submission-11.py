class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        set1 = {}

        for char in s:
            set1[char] = set1.get(char, 0) + 1
        for char in t:
            if char in set1 and set1[char] > 0:
                set1[char] = set1.get(char) -1
            else:
                return False
        return True