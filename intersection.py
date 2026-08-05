class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
       return list(set(nums1) & set(nums2))  
        

ans = Solution()
result = ans.intersection([1,2,2,1],[2,2,1])
print(result)