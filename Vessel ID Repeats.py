# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - Vessel ID Repeats
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A naval radar system tracks vessel IDs passing through a checkpoint. 
Given a sequence of vessel IDs, determine whether any vessel has been detected
more than once during the monitoring window.

Example:
    vessels: [101, 204, 305, 101, 402]
    Output: True
"""
class Solution:
    def __init__(self, vessels: list[int]):
        # call syslogs automatically on instantiation
        self.result = self.repID(vessels)
    
    def repID(self, vessels: list[int]) -> bool:
        IDset = set()
        for n in vessels:
            if n in IDset:
                return True
            IDset.add(n)
        return False


        
# test data
vessels = [101, 204, 305, 101, 402]

# create an instance; repID runs automatically
sol = Solution(vessels)

# access result from the attribute
print(sol.result)
