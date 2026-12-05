def solution(A):
    #Initialize pointers at both ends of the array
    left = 0
    right = len(A)-1

    count = 0
    previous = -1

    while left <= right: #Continue until the pointers cross
        if abs(A[left]) >= abs(A[right]): #Compare the absolute values at both pointers
            current = abs(A[left])
            left += 1
        else:
            current = abs(A[right])
            right -= 1

        if current != previous: #Count the value if it hasn't been counted yet
            count += 1
            previous = current

    return count

print(solution([-5, -3, -1, 0, 3, 6]))
