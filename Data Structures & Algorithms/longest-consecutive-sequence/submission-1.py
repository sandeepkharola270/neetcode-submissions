class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st=set(nums)
        maxLen=0
        for num in st:
            if num-1 not in st:
                count=0
                while num in st:
                    count+=1
                    num+=1
                maxLen=max(maxLen,count)
        return maxLen

        