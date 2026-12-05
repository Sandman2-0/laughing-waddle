def solution(A):
    A.sort()

    count = 0

    for i in range(len(A)-1, 1, -1):    #Iterate backwards through 
                                        #each possible largest side
        #Initialize two pointers
        left = 0
        right = i-1

        while left < right: #Continue until the pointers meet
            if A[left] + A[right] > A[i]: #Check if a valid triangle can be formed
                                          #Follows formula: a+b>c

                #Since A is sorted, all elements between left and right
                #(excluding right) also form valid triangles with A[right] and A[i]
                count += right - left #Adding those middle elements to count
                right -= 1
            else:
                left += 1 #Try a larger value for the smaller side

    return count

print(solution([10, 2, 5, 1, 8, 12]))
