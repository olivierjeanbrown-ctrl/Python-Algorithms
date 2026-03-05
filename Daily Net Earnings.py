# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - Daily Net Earnings
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A shipping company tracks daily net profit and loss across a trade route over several months. 
Values can be positive or negative. 
Find the contiguous sequence of days that produced the highest total return. 
Return the total value of that sequence.

Example:
    Daily: [-3, 2, 1, -1, 4, -2, 3, -8, 2]
    Output: 7
"""
class Solution:
    def __init__(self, daily: list[int]):
        # call net automatically on instantiation
        self.result = self.net(daily)
    
    def net(self, daily: list[int]) -> int:
        maxSub = daily[0]
        curSub = 0
        
        for n in daily:
            if curSub <= 0:
                curSub = 0
            curSub += n
            maxSub = max(maxSub, curSub)
        return maxSub

        
# test data
daily = [-3, 2, 1, -1, 4, -2, 3, -8, 2]

# create an instance; net runs automatically
sol = Solution(daily)

# access result from the attribute
print(sol.result)
