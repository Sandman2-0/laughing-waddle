def solution(A):
    if len(A) == 0: #Check if the array is empty
        return 0    #Return 0 if true

    A.sort()    #Sort the array using pythons built-in Timsort.
                #Worst-case time complexity: O(N log N)   

    count = 1 #Count the first distinct value

    #Compare each element to the previous element
    for i in range(1, len(A)):
        if A[i] != A[i-1]:
            count += 1

    return count

print(solution([2, 1, 1, 2, 3, 1]))
