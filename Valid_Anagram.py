class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted(s)!= sorted(t):
         return False
        else :
            return True

ans = Solution()

result = ans.isAnagram("racecar", "carrace")
print(result)
        