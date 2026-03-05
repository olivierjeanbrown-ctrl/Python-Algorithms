# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - Voltage Readings
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A monitoring system records voltage readings from a series of sensors throughout the day. 

Given a list of voltage readings and a target combined threshold, 
return the indices of the two readings that together exactly reach the target. 

Assume exactly one valid pair exists.

Example:
    Voltages: [50, 45, 60, 30, 32, 70]
    Target: [102]
    Output: [4, 5]
"""
class Solution:
    def __init__(self, nums: list[int], target: int):
        # call thresh automatically on instantiation
        self.result = self.thresh(nums, target)
    
    def thresh(self, nums: list[int], target: int):
        # hm is a hashmap to store {elements:indices} from nums
        hm = {}
        
        # for each index and element(number) from nums...
        for i, n in enumerate(nums):
            # initialize delta for optimized code
            delta = target - n
            if delta in hm:
                return i, hm[delta]
            hm[n] = i
        
# test data
readings = [50, 45, 60, 30, 32, 70]
target = 102

# create an instance; thresh runs automatically
sol = Solution(readings, target)

# access result from the attribute
print(sol.result)
