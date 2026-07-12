# 4. Write a program to enter P, T, R and calculate simple Interest.

p = float(input("enter the principal amount:"))
t = float (input("enter the time in years :"))
r = float (input("enter the rate of interest :"))

I = p * t * r / 100

print('simple interest is' +  str(I))