# contains duplicate

from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) != len(set(nums)) :
            return True
        else:
            return False

ans = Solution()

result = ans.hasDuplicate((1,2,2,3))
print(result)