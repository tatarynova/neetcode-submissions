class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        listS = []
        listT = []
        for x in s:
            listS.append(x)
        for y in t:
            listT.append(y)
        listS.sort()
        listT.sort()
        if listS == listT:
            return True
        else:
            return False