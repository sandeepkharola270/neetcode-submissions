class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=defaultdict(int)
        for num in nums:
            count[num]+=1

        heap=[]
        for num,c in count.items():
            heap.append((-c,num))
        
        heapq.heapify(heap)
        res=[]
        for _ in range(k):
            _,num=heapq.heappop(heap)
            res.append(num)
        return res
        