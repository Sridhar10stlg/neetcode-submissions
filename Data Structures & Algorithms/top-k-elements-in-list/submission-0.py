class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countHash = {}
        bucket = [[] for _ in range(len(nums)+1)]
        print(bucket)

        for number in nums:
            countHash[number] = countHash.get(number, 0) + 1

    
        for number,freq in countHash.items():
            bucket[freq].append(number)

        print(bucket)
        result = []

        for i in range(len(bucket)-1,0,-1):
            result.extend(bucket[i])
            if len(result) >= k:
                return result[:k]
