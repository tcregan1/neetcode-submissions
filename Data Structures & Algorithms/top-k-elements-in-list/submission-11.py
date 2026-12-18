class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        ret = []
        for x in nums:
            res[x] = res[x] + 1
        res = sorted(res, key=res.get, reverse=True)[:k]
        return res