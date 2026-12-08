class Solution:
    def helper(self, i,curcomb, combs,nums,target,total):
        if total == target:
            combs.append(curcomb.copy())
            return
        if i >= len(nums) or total>target:
            return
        curcomb.append(nums[i])
        self.helper(i, curcomb,combs, nums,target, total+nums[i])
        curcomb.pop()
        self.helper(i+1, curcomb,combs, nums,target,total)
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs = []
        self.helper(0,[],combs,nums,target,0)
        return combs
        