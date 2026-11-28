class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        mapping = {}

        for i in s:
            if i in mapping:
                mapping[i] += 1
            else:
                mapping[i] = 1

        for i in t:
            if i not in mapping:
                return False

            mapping[i] -= 1

            if mapping[i] < 0:
                return False

        return True