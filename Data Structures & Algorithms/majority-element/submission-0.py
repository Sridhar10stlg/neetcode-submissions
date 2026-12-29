class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashMap = defaultdict(int)
        result = 0
        maxCount = 0

        for curr_number in nums:
            hashMap[curr_number] += 1
            if maxCount < hashMap[curr_number]:
                result = curr_number
                maxCount = hashMap[curr_number]
                # print(result)

        # print(hashMap, result)
        return result
        
        