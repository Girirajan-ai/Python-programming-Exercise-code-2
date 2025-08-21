def gcd(a,b):
 while b != 0:
    a,b=b,a%b
 return a
num_1 = 1548008755920
num_2 = 2503700422160
print("The gcd of the given two numbers is:",gcd(num_1,num_2))