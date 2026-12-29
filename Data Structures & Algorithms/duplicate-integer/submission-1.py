class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        containsDuplicate = False
        numsDict = {}
        for number in nums:
            if number not in numsDict:
                numsDict[number] = 1
            else:
                numsDict[number] += 1
                containsDuplicate = True
        print(numsDict)
        return containsDuplicate