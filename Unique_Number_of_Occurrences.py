class Solution:
    def occurrenceNumber(arr):
        occurrence = []
        for i in set(arr):
            occurrence.append(arr.count(i))
        
        for i in range(len(occurrence)):
            for j in range(i+1, len(occurrence)):
                if occurrence[i] == occurrence[j]:
                    return False
                else:
                   return True
                
result = Solution.occurrenceNumber([1,2,3,3,4,4,4])
print(result)
        