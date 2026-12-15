class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        li=defaultdict(list)
        for st in strs:
            sorted_key="".join(sorted(st))
            li[sorted_key].append(st)
        return list(li.values())
            
        