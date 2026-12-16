class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp=defaultdict(int)
        maxCount=0
        left=0
        for right in range(len(s)):
            mp[s[right]]+=1
            while mp[s[right]]>1:
                mp[s[left]]-=1
                left+=1
            maxCount=max(maxCount,right-left+1)
        return maxCount
        

        