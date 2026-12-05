def solution(A):
    A.sort() #Sort the array using Python's built-in Timsort

    N = len(A)

    product1 = A[N-1] * A[N-2] * A[N-3] #Calculate the product of the 
                                        #three largest values

    #Calculate the product of the two smallest values and the largest value
    product2 = A[0] * A[1] * A[N-1]

    #Return the larger product
    if product1 > product2:
        return product1
    else:
        return product2

print(solution([-3, 1, 2, -2, 5, 6]))
