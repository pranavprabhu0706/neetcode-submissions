class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups=defaultdict(int)

        for i in range(0,len(nums)):
            groups[nums[i]]+=1
        
        result=dict(sorted(groups.items(), key=lambda x:x[1], reverse=True))

        #return the result until k
        return list(result.keys())[:k]