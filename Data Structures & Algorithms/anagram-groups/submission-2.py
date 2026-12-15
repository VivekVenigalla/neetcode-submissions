class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {}
        returnValue = []
        count = 0;
        for n in range(len(strs)):
            check = dictionary.get("".join(sorted(strs[n])))
            if check != None: # anagram found
                returnValue[check].append(strs[n])
            else: # no anagram found make new list
                returnValue.append([strs[n]])
                dictionary["".join(sorted(strs[n]))] = count
                count += 1
        return returnValue