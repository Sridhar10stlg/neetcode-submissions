class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)
        print(n)


        maxNumberOfConsecutive1s = 0

        count = 0
        for i in range(0, n):
            if nums[i] == 1:
                count += 1
                if count > maxNumberOfConsecutive1s:
                    maxNumberOfConsecutive1s = count
            else:
                count = 0

        return maxNumberOfConsecutive1s