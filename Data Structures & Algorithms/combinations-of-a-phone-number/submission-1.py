class Solution:
    def helper(self, i,curcomb,combs,digits,letDig):
        if len(curcomb) == len(digits):
            combs.append(curcomb)
            return
        if i >= len(digits):
            return
        for char in letDig.get(digits[i], []):
            self.helper(i+1,curcomb + char,combs,digits,letDig)
        
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        letDig = {
            '2':['a','b','c'],
            '3':['d','e','f'],
            '4':['g','h','i'],
            '5':['j','k','l'],
            '6':['m','n','o'],
            '7':['p','q','r','s'],
            '8':['t','u','v'],
            '9':['w','x','y','z']
        }
        combs = []
        self.helper(0,"",combs,digits,letDig,)
        return combs
        