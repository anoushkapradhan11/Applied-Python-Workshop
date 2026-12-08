""" This script computes the sum of factorial of a list of numbers"""
import math
def factorial(numbers):
    total=0
    for n in numbers:
        total+=math.factorial(n)
    return total
