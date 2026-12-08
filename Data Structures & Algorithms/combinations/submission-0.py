class Solution:
    def helper(self,i,curcomb,combs,n,k):
        if len(curcomb) == k:
            combs.append(curcomb.copy())
            return
        if i>n:
            return
        curcomb.append(i)
        self.helper(i+1, curcomb,combs,n,k)
        curcomb.pop()
        self.helper(i+1,curcomb,combs,n,k)

    def combine(self, n: int, k: int) -> List[List[int]]:
        combs = []
        self.helper(1, [], combs,n,k)
        return combs
        