#linear search


def linear(nums,target):
    for i in range(len(nums)):
        if nums[i] == target:
            return target
        
ans = linear([2,3,4,8],4)
print(ans)
    