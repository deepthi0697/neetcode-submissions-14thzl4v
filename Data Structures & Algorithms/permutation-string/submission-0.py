class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq1 = {}
        freq2 = {}

        for i in range(len(s1)):
            freq1[s1[i]] = freq1.get(s1[i], 0) + 1
        
        L=0

        for R in range(len(s2)):
            freq2[s2[R]] = freq2.get(s2[R],0)+1

            while R-L+1 > len(s1):
                freq2[s2[L]] = freq2.get(s2[L]) - 1
                if freq2[s2[L]] == 0:
                    del freq2[s2[L]]
                L+=1
                
            if freq1 == freq2:
                return True
        return False
        