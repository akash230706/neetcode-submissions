class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap={}
        a=[[] for i in range(len(nums)+1)]
        for i in nums:
            hashmap[i]=1+hashmap.get(i,0)
        for i,j in hashmap.items():
            a[j].append(i)
        res=[]
        for i in range(len(a)-1,0,-1):
            for j in a[i]:
                res.append(j)
                if len(res)==k:
                    return res