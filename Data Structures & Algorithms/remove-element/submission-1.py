class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        tmpArr = []
        for number in nums:
            # print(number)
            if number != val:
                tmpArr.append(number)
        for i in range(len(tmpArr)):
            # print(i)
            nums[i] = tmpArr[i]
            # print(nums)
        # print(len(tmpArr))
        return len(tmpArr)