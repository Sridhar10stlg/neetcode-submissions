class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        resultDict = defaultdict(list)

        for each_string in strs:
            count = [0]*26
            for letter in each_string:
                letterIndex = ord(letter) - ord('a')
                count[letterIndex] += 1

            resultDict[tuple(count)].append(each_string)
            # print(resultDict)
        # print(type(resultDict.values()))
        return list(resultDict.values())