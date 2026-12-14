class Solution:
    def helper(self,i,curcomb,combs,nums,target,total):
        if total == target:
            combs.append(curcomb.copy())
            return
        if i>=len(nums) or total>target :
            return
        curcomb.append(nums[i])
        self.helper(i+1, curcomb,combs,nums,target,total+nums[i])
        curcomb.pop()
        while i+1<len(nums) and nums[i] == nums[i+1]:
            i+=1
        self.helper(i+1, curcomb,combs,nums,target,total)

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        curcomb,combs = [],[]
        candidates.sort()
        self.helper(0, curcomb,combs,candidates, target,0 )
        return combs
        