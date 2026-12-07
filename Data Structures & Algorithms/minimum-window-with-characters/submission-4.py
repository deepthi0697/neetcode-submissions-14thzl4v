class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freqS = {}
        freqT = {}
        res = ""

        for c in t:
            freqT[c] = freqT.get(c, 0) + 1
        
        have = 0
        need = len(freqT)
        L = 0

        for R in range(len(s)):
            c = s[R]
            freqS[c] = freqS.get(c, 0) + 1
            if c in freqT and freqS[c] == freqT[c]:
                have += 1

            while have == need:
                if res == "" or R - L + 1 < len(res):
                    res = s[L:R+1]
                freqS[s[L]] -= 1
                if s[L] in freqT and freqS[s[L]] < freqT[s[L]]:
                    have -= 1
                if freqS[s[L]] == 0:
                    del freqS[s[L]]
                L += 1

        return res