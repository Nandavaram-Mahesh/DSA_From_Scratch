# 1. Access & Traversal

# Problem: Given an array of integers, print all the elements on a single line separated by spaces.
# Example: [1,2,3,4] → 1 2 3 4

def accessAndTraversal(arr):
    for i in arr:
        print(i, end=" ")

# Client Code
arr = [1, 2, 3, 4]
# accessAndTraversal(arr)


# 2. Insertion

# Problem: Insert an element x = 10 at index 2 in array [1,2,3,4].
# Output: [1,2,10,3,4]

def insertAnElement(arr,x,index):
    arr.insert(index,x)
    return arr 

# Client Code
# print(insertAnElement(arr,10,2))


# 3. Deletion

# Problem: Delete the element at index 1 from [5,10,15,20].
# Output: [5,15,20]

def removeElement(arr,index):
    arr.pop(index)
    return arr

# print(removeElement(arr,1))

# 4. Searching

# Problem: Given an array and a number x, check if x exists in the array.
# Example: [2,4,6,8], x=6 → Yes

def checkValueExists(arr,val):
    
    # exists = False   # Flag
    # for i in arr:
    #     if i == val:
    #        exists = True 
    # return exists
    
    return  val in arr

# Client Code
arr = [2,4,6,8]
# print(checkValueExists(arr,6))


# 5. Updating

# Problem: Replace the element at index 3 in [1,2,3,4,5] with 99.
# Output: [1,2,3,99,5]

def updateValue(arr,val,index):
    arr[index] = val
    return arr

# Client Code

arr = [1,2,3,4,5]
# print(updateValue(arr,88,4))

# 6. Min/Max

# Problem: Find the maximum element in [3,7,2,9,5].
# Output: 9

def findMinMax(arr):
    max_elem = max(arr)
    return max_elem

# Client Code
# print(findMinMax(arr))

# 7. Sum

# Problem: Find the sum of elements in [1,2,3,4].
# Output: 10

def sum_of_elm(arr):
    sum_elem = sum(arr)
    return sum_elem

# Client Code
# print(sum_of_elm(arr))


# 8. Reverse

# Problem: Reverse [1,2,3,4,5].
# Output: [5,4,3,2,1]

def reverseArr(arr):
    arr.reverse()
    return arr

# Client Code
# print(reverseArr(arr))

# 9. Counting

# Problem: Count the occurrences of 2 in [1,2,3,2,4,2].
# Output: 3

def countValues(arr,elem):
    return arr.count(elem)

# Client Code
arr = [1,2,3,2,4,2]
# print(countValues(arr,2))


# 10. Sorting

# Problem: Sort [4,2,7,1,3] in ascending order.
# Output: [1,2,3,4,7]


def sortValues(arr):
    arr.sort() # Ascending or Increasing Order(smaller to Bigger)
    # arr.sort(reverse=True)  # Descending or Decreasing Order(Bigger to Smaller)
    return arr

# Client Code
arr = [4,2,7,1,3]
# print(sortValues(arr))

# # Read
# print(arr[1])
# # Write
# arr[1]=5
# print(arr)
# #Append
# arr.append(15)
# print(arr)
# # pop
# print(arr.pop())
# # Insert(index,val)
# arr.insert(2,18)
# print(arr)
# # pop(ind)
# arr.pop(3)
# print(arr)
# # Iteration
# for i in arr:
#     # print(i,end=' ')
#     pass
# # Search
# # print( 2 in arr)

# arr1 = [x for x in range(15,25)]
# arr2 = [x for x in range(25,45)]

# arr1.extend(arr2) # [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44]
# # arr1.append(arr2) # [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44]]
# print(arr1)

# Shallow Copy
# a = [[1,2],[3,4]]
# b = a[:]
# b[0][0] = 99
# print(a)

# Deep Copy
# import copy
# # Non Nested List
# k = [1,2,3]
# l = copy.deepcopy(k)
# l[2]=5
# print(k)
# print(l)

# # Nested List
# b = copy.deepcopy(a)
# b[0][0]=99
# print(a)
# print(b)


# Multiplication Trap
arr = [[0]*3]*2
arr[0][0] = 1
print(arr) # [[1, 0, 0], [1, 0, 0]]

mul_arr = [[0]*3 for _ in range(2)]
mul_arr[0][0] = 1
print(mul_arr)