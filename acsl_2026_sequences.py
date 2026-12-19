#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'findSequences' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING numbers as parameter.
#


def arithmetic(nums):
    seq = list(nums)
    difference = seq[1] - seq[0]            #makes sure its + for add and - for subtract
    for i in range(2, len(seq)):
        if seq[i] - seq[i - 1] != difference:
            return "X"
    return f"A{int(difference)}"


def geometric(nums):
    seq = list(nums)
    if seq[0] > seq[1]:
        divisor = seq[0] / seq[1]
        if divisor != int(divisor):
            return "X"
        for i in range(2, len(seq)):
            if seq[i-1] / seq[i] != divisor:
                return "X"
        divisor = divisor * -1
        return f"G{int(divisor)}"
    elif seq[0] < seq[1]:
        multiplier = seq[1] / seq[0]
        if multiplier != int(multiplier):
            return "X"
        for i in range(2, len(seq)):
            if seq[i] / seq[i - 1] != multiplier:
                return "X"
        return f"G{int(multiplier)}"                       #can't have float for multiplier
    
    
def fibonacci(nums):
    seq = list(nums)
    for i in range(2, len(seq)):
        if seq[i] != seq[i - 1] + seq[i - 2]:
            return "X"
    n = seq[1] - seq[0]
    return f"F{int(n)}"
        

def triangular(nums):
    seq = list(nums)
    if seq[1] > seq[0]:                                 #n going to be positive
        n = seq[1] - seq[0]
        for i in range(2, len(seq)):
            if seq[i] != seq[i-1] + (n+(i-1)):
                return "X"
        return f"T{n}"
    if seq[1] < seq[0]:                                 #n going to be negative
        n = seq[0] - seq[1]           
        for i in range(2, len(seq)):
            if seq[i] != seq[i-1] - (n+(i-1)):
                return "X"
        n = n * -1
        return f"T{int(n)}"

def checkForPattern(seq):
    found = []
    for check in (arithmetic, geometric, fibonacci, triangular):
        result = check(seq)
        if result is not None and result != "X":
            found.append(result)
    return found

def findSequences(numbers):
    nums = []
    for x in numbers.split():
        try:
            nums.append(int(x))
        except ValueError:
            return ("Please enter a valid input")
    if len(nums) < 0:
        return ("Please enter a valid input")
    output = []
    start = 0                           #where the sequence starts
    
    while start + 2 < len(nums):
        end = start + 3                 #first 3 numbers
        while end < len(nums) and checkForPattern(nums[start:end + 1]) != []:
            #keep growing the pattern one index at a time                               
            end = end +1
        patterns = checkForPattern(nums[start:end])
        for p in patterns:
            output.append(p)
        start = end                              #the next pattern starts when the las one ends
        
    return " ".join(output)                      #prints joined output

            
def main():
    nums = "1 3 5 7"
    print(findSequences(nums))
main()
#def triangular(nums)
'''
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    nums = input()

    result = findSequences(nums)

    fptr.write(result + '\n')

    fptr.close()
'''
