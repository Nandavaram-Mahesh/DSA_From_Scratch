# Initial Thinking 

# s = 'python'
# print(s[0])
# print(s[1])
# print(s[2])
# print(s[3])
# print(s[4])
# print(s[5])

# Refactor 1 - use functions for each operation

# def string_indexing(s,index):
#     return s[index]

# Refactor 2 - use class and put all the related functions in one place
 
#  class CustomString:
    
    # def __init__(self,s):
    #     self.s = s
    
    # def string_indexing(s,index):
    #   return s[index]
    
    

class CustomString:
    
    def __init__(self,s):
        self.s = s
        
    def string_indexing(self,index:int)->str:
        return self.s[index]

    def string_slicing(self,start:int,end:int)->str:
        return self.s[start:end]

    def string_slicing_with_step(self,start:int,end:int,step:int)->str:
        return self.s[start:end:step]


    def string_reversing(self,s:str)->str:
        return self.s[::-1]


     

s = 'python'



# Refactor 1 - Client Code

# # indexing
# print(string_indexing(s,0))

# # Slicing
# print(string_slicing(s,0,2))

# # Slicing with step
# print(string_slicing_with_step(s,0,5,2))

# # string reversing
# print(string_reversing(s))


# Refactor 2 - Client Code

# # indexing
custom_string = CustomString(s)

print(custom_string.string_indexing(0))

