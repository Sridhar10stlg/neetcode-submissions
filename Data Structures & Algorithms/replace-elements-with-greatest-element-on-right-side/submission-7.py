class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        length = len(arr)
        ans = [0]*length
        maxNumber = 0
        ans[length-1] = -1
        for i in range(length-2, -1, -1):
            maxNumber = max(arr[i+1], maxNumber)
            ans[i] = maxNumber

        return ans