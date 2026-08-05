# Check if Array is Sorted 

def checkarray(array):
    if array.sort():
        return "array is a sorted"
    else:
        return " array is not a sorted"

ans = checkarray([1,2,5,3,4])
print(ans)