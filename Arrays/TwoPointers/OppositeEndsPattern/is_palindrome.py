# Initial Version - Lot Of mistakes

# def is_palindrome(palindrome_str:str):
#     # Convert Capital To small
#     cleaned_str = palindrome_str.lower()
#     # Strip empty spaces
#     cleaned_str = cleaned_str.strip()
#     # replace non alpha chars with "" 
#     for char in cleaned_str:
#         if not char.isalpha():
#             cleaned_str = cleaned_str.replace(char,"")
#     # Check if it is Palindrome
    
#     left  = 0
#     right = len(cleaned_str)-1
    
#     while left<right:
        
#         if cleaned_str[left]==cleaned_str[right]:
#             left+=1
#             right-=1
#         else:
#             return False
        
#         return True       





# Client Code
# is_palindrome("A man, a plan, a canal: Panama")

# Corrected Version
def is_palindrome(palindrome_str:str):
    
    # Converting Capital To small 
        # Time Complexity
        # Scans the entire string → O(n) time.
        # Makes a new string → O(n) space.
    uncleaned_str = palindrome_str.lower()
    
    # Cleaning the string of non alphanumeric characters and join it together
        # Time Complexity
            # Iterates once through s → O(n) time.
            # Builds another new string → O(n) space.
    cleaned_str = "".join(ch for ch in uncleaned_str if ch.isalnum())
    
    # Check if it is Palindrome    
    left  = 0
    right = len(cleaned_str)-1
    # Time Complexity
        # Two pointers check
            # At most n/2 comparisons → O(n) time.
            # Uses constant extra variables → O(1) space.
    while left<right:
        
        if cleaned_str[left]!=cleaned_str[right]:
            return False
        left+=1
        right-=1
        
    return True       


# Final Complexity
    # Time Complexity: O(n)
        # (lowercasing + filtering + palindrome check all linear).

    # Space Complexity: O(n)
        # (extra string cleaned is proportional to input size).

# Client Code
# result = is_palindrome("A man, a plan, a canal: Panama")
# print(result)



# Optimized Version
def is_validPalindrome(palindrome_str:str)->bool:
    left,right = 0,(len(palindrome_str)-1)
    
    while left<right:
        # if left elem is non alnum then we are skipping the elem
        while left<right and not palindrome_str[left].isalnum():
            left+=1
        # if right elem is non alnum then we are skipping the elem
        while left<right and not palindrome_str[right].isalnum():
            right-=1
        if palindrome_str[left].lower()!=palindrome_str[right].lower():
            return False
        left+=1
        right-=1
    return True

# Final Complexity
    # Time Complexity: O(n)
    # Space Complexity: O(1) ✅
    
result = is_validPalindrome("A man, a plan, a canal: Panama")
print(result)

