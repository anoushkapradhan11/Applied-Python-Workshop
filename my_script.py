#Print sum of the factorials of the list of numbers
import math
numbers=[5,7,11]
sum=0
for i in numbers:
    sum+=math.factorial(i)
print(sum)