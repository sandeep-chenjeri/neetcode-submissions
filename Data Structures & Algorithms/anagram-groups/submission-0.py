class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res={}
        for i in strs:
            key=list(i)
            key.sort()
            key="".join(key)
            if key in res.keys():
                res[key].append(i)
            else:
                res[key]=[i]
        ans=[j for j in res.values()]
        return ans
        