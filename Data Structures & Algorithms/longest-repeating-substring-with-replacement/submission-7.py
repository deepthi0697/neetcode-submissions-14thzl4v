class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # total = 0
        # for R in range(len(s)):
        #     count = 1
        #     L=0
        #     while L < len(s):
        #         while k < 0:
        #             k += 1
        #             count -= 1

        #         if R!=L and s[R] != s[L] and k>0:
        #             count += 1 
        #             k-=1
        #         if R!=L and s[R] == s[L]:
        #             count +=1
        #         L +=1
        #     total = max(count,total)  

               

        # return total

        L = 0
        total = 0
        freq = {}

        for R in range(len(s)):

            # 1. Expand
            freq[s[R]] = freq.get(s[R], 0) + 1

            # 2. Shrink while invalid
            while (R - L + 1) - max(freq.values()) > k:
                freq[s[L]] -= 1
                L += 1

            # 3. Update result
            total = max(total, R - L + 1)

        return total