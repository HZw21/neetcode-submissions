from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        asd = {}
        for element in strs:
            if "".join(sorted(element)) in asd:
                asd["".join(sorted(element))].append(element)
            else:
                asd["".join(sorted(element))] = [element]
        return list(asd.values())