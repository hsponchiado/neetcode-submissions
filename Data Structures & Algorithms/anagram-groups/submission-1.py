class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for w in strs:
            arr = [0] * 26
            for c in w:
                arr[ord(c) - ord('a')] += 1
            res[tuple(arr)].append(w)
        return list(res.values())


            

        