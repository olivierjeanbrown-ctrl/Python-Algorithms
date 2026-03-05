# -*- coding: utf-8 -*-
"""
Project: Python Algorithms - Grouping Product Codes
Python v.3.12.11

@author: Dr. Olivier Jean Brown

A retail analytics team needs to understand product co-occurrence patterns across transactions. 
Given a list of transactions where each transaction is a list of product codes, 
group the transactions that contain the same set of product codes 
regardless of the order they appear in.

Example:
    transacts: [["cpu","ram","storage"], ["ram","storage","cpu"], 
                ["powersupp","mboard"], ["mboard","powersupp"], ["storage"]]
    Output: [
              ["cpu","ram","storage", "ram","storage","cpu"],
              ["powersupp","mboard", "mboard","powersupp"],
              ["storage"]
              ]
    
"""
class Solution:
    def __init__(self, transacts: list):
        # call syslogs automatically on instantiation
        self.result = self.prodCodes(transacts)
    
    def prodCodes(self, transacts: list):
        # first we should probably sort the lists
        
        hm = {}
        for s in transacts:
            key = tuple(sorted(s))
            # example key = ("cpu","ram","storage")
            if key not in hm:
                # first instance, initialize list
                # example key = {("cpu","ram","storage"):[]}
                hm[key] = []
            # for the key, value is list appending s
            # example key = {("cpu","ram","storage"):[["cpu","ram","storage]], ["ram", "cpu", "storage"]]}
            hm[key].append(s)
        return list(hm.values())


        
# test data
transacts = [["cpu","ram","storage"], ["ram","storage","cpu"], ["powersupp","mboard"], ["mboard","powersupp"], ["storage"]]
# create an instance; prodCodes runs automatically
sol = Solution(transacts)

# access result from the attribute
print(sol.result)
