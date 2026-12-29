class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        SDictionary = {}
        TDictionary = {}

        lens, lent = len(s), len(t)

        if lens != lent:
            return False
        else:
            for i in range(0,lens):
                if s[i] not in SDictionary:
                    SDictionary[s[i]] = 1
                else:
                    SDictionary[s[i]] += 1
                if t[i] not in TDictionary:
                    TDictionary[t[i]] = 1
                else:
                    TDictionary[t[i]] += 1

        if SDictionary == TDictionary:
            return True
        else:
            return False
            