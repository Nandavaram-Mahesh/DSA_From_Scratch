# Brute Force Approach

# Optimized Approach
def two_sum_sorted(arr,target):
    left,right = 0,(len(arr)-1)
    
    while left<right:
        two_sum = arr[left]+arr[right]
        if two_sum==target:
            return [left,right]
        elif two_sum<target:
            left+=1
        else:
            right-=1
    return []
            
# Questions to clarify from interviewer

# Is the array Sorted? - Yes 
    # Is it sorted Ascending or descending?
# Will there always be two numbers? - No
# What to return if the arr is empty or have only one value? - If empty return [] , if only one value return []

# Client Code
result =two_sum_sorted([1, 2, 3, 4, 6], 6)
print(result)