class Solution:
    def helper(self,i,nums):
        if i == len(nums):
            return [[]]
        resPerms =[]
        seen = set()
        perms = self.helper(i+1, nums)
        for p in perms:
            for j in range(len(p)+1):
                pCopy = p.copy()
                pCopy.insert(j,nums[i])
                if tuple(pCopy) not in seen:
                    seen.add(tuple(pCopy))
                    resPerms.append(pCopy)
        return resPerms

    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        return self.helper(0, nums)