
# String Indexing
def string_indexing(s:str,index:int)->str:
    return s[index]

# String Slicing
def string_slicing(s:str,start:int,end:int)->str:
    return s[start:end]

def string_slicing_with_step(s:str,start:int,end:int,step:int)->str:
    return s[start:end:step]


# String Reversing
def string_reversing(s:str)->str:
    return s[::-1]

# String Splitting
def default_string_split(s:str)->list:
    return s.split()

def string_split_with_delimiter(s:str,delimiter:str)->list:
    return s.split(delimiter)

def string_split_with_maxsplit(s:str,maxsplit:int)->list:
    return s.split(maxsplit=maxsplit)

