class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp=defaultdict(int)
        left=0
        count=0
        maxSize=0
        for right in range(len(s)):
            mp[s[right]]+=1
            maxSize=max(maxSize,mp[s[right]])
            windowSize=right-left+1
            if windowSize - maxSize > k:
                mp[s[left]]-=1
                left+=1
            count=max(count,right-left+1)
        return count  