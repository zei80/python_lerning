# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 12:17:30 2026

@author: Pouyesh Rayaneh
"""

score =(20,18,19,15.5)
t =sum(score)
print(t/len(score))
m= max(score)
print(m)
name1 ={86,36,25,21,21,14,17}
name2 ={86,21,14,25,52,78}
print(name1.union(name2))
print(name1.intersection(name2))
print(name1.difference(name2))
print(name2.difference(name1))
name2.add(55)
print(name2)

