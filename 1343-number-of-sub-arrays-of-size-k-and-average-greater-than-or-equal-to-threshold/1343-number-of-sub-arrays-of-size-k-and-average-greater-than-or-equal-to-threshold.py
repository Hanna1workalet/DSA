class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        myList = list()
        total = 0
        average = 0
        count = 0
        for i in range(len(arr)):
            if len(myList) == k:
                total -= myList.pop(0)
            myList.append(arr[i])
            total += arr[i]
            average = total/k
            if average >= threshold and len(myList) == k:
                count += 1
        return count
            
