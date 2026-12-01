class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        dp = {}
        
        def backtrack(i):

            if i in dp:
                return dp[i]

            dp[i] = 1
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    dp[i] = max(dp[i], 1 + backtrack(j))

            return dp[i]
            
    
        return max(backtrack(i) for i in range(len(nums)))