arr = [1,3,5,6,2,8] 
target = 6
result=[]


def findElement(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return True
    
    return False



result = findElement(arr, target)


print(result)
            

