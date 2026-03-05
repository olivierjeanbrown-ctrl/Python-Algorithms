# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - Interval Indices
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A defence intelligence system records signal strength measurements from a satellite at regular intervals. 
The measurements are sorted in ascending order. 
Given a target combined signal strength, find the two interval indices 
whose measurements sum to exactly that target. The same interval cannot be used twice.

Example:
    signals = [2, 5, 8, 14, 21]
    target = 23
    Output: [0, 4]
    
"""
class Solution:
    def __init__(self, signals: list, target: int):
        # call syslogs automatically on instantiation
        self.result = self.intIndices(signals, target)
    
    def intIndices(self, signals: list, target: int) -> list[int]:
        l, r = 0, len(signals) - 1
        
        while l < r:
            current = signals[l] + signals[r]
            if current == target:
                return [l, r]
            elif current > target:
                r -= 1
            else:
                l += 1
            
        
# test data
signals = [2, 5, 8, 14, 21]
target = 23
# create an instance; intIndices runs automatically
sol = Solution(signals, target)

# access result from the attribute
print(sol.result)
