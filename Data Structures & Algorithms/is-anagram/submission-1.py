class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sC = sorted(Counter(s).items())
        tC = sorted(Counter(t).items())

        print(sC,tC)

        if sC == tC:
            return True
        return False