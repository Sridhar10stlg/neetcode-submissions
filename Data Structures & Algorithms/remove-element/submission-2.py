class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        tmpArr = []
        for number in nums:
            if number != val:
                tmpArr.append(number)
        for i in range(len(tmpArr)):
            nums[i] = tmpArr[i]
        return len(tmpArr)