def solution(A):
    A.sort()

    #Iterate through all adjacent triplets
    for i in range(len(A)-2):
        if A[i] + A[i+1] > A[i+2]:  #Check if the two smaller sides add up
                                    #to more than the largest side
            return 1

    return 0 #No valid triangle was found

print(solution([10, 2, 5, 1, 8, 20]))
