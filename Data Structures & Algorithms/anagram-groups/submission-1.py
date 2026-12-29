class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for words in strs:
            count = [0]*26
            for letter in words:
                curr_letter_count_index = ord(letter) - ord('a')
                count[curr_letter_count_index] += 1

            result[tuple(count)].append(words)

        return list(result.values())