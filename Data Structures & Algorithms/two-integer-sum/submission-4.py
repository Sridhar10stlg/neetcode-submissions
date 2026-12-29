class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsMap = {}
        lenOfNums = len(nums)

        for i in range(lenOfNums):
            numsMap[nums[i]] = i

        print(numsMap)
        
        for i in range(lenOfNums):
            otherN = target - nums[i]
            print("OtherN",otherN)
            if otherN in numsMap and numsMap[otherN]!=i:
                return [i, numsMap[otherN]]


