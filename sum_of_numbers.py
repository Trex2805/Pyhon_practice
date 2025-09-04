#Ist logic to find the  sum of numbers using range funtions 

total_sum = sum(range(1,51))
print( "The sum of all numbers from 1 to 50 is:",   total_sum)

# 2nd logic without range functions uing loops concepts

num = 0

num2 =1
while num2 <= 50:
    num += num2
    num2 += 1
print("The sum of all numbers from 1 to 50 is:", num)