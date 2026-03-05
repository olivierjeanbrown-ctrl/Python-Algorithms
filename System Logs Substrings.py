# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - System Logs Substrings
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A cybersecurity system logs incoming packet identifiers as a string of characters. 
Find the length of the longest sequence of consecutive packet identifiers 
that contains no repeated identifier.

Example:
    syslogs: ['cnsvscnsvt']
    Output: 5
"""
class Solution:
    def __init__(self, syslogs: list[str]):
        # call syslogs automatically on instantiation
        self.result = self.subStr(syslogs)
    
    def subStr(self, syslogs: list[str]) -> int:
        charSet = set()
        l = 0
        maxSet = 0
        
        for r,c in enumerate(syslogs):
            while c in charSet:
                charSet.remove(syslogs[l])
                l += 1
            charSet.add(c)
            maxSet = max(maxSet, r - l + 1)
        return maxSet

        
# test data
syslogs = 'cnsvscnsvt'

# create an instance; subStr runs automatically
sol = Solution(syslogs)

# access result from the attribute
print(sol.result)
