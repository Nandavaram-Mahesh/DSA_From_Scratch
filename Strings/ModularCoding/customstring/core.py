from .utils import (string_indexing,string_slicing,string_slicing_with_step,
                    string_reversing,string_split_with_delimiter,
                    default_string_split,string_split_with_maxsplit)
from .analysis import *
class CustomString:
    def __init__(self,s):
        self.s = s
    
    def string_indexing(self,index):
        return string_indexing(self.s,index)
    
    def string_slicing(self,start,end):
        return string_slicing(self.s,start,end)
    
    def string_slicing_with_step(self,start,end,step):
        return string_slicing_with_step(self.s,start,end,step)
    
    def string_reversing(self):
        return string_reversing(self.s)
    
    def string_split_with_delimiter(self,delimiter):
        return string_split_with_delimiter(self.s,delimiter)
    
    def default_string_split(self):
        return default_string_split(self.s)
    
    def string_split_with_maxsplit(self,maxsplit):
        return string_split_with_maxsplit(self.s,maxsplit)
    