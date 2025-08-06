#program to check if a number is prime or not
num = int(input("Enter a number: "))
if num > 1:
	for i in range(2, int(num ** 0.5) + 1):
		if (num % i) == 0:
			print(num, "is not a prime number")
			break
	else:
		    print(num, "is a prime number")
else:
	print(num, "is not a prime number")




# Program to check if a number is prime or not by using a function
'''def is_prime(n):
	if n > 1:
		for i in range(2, int(n ** 0.5) + 1):
			if (n % i) == 0:
				return False
		return True
	else:
		return False
n=int(input("Enter a number: "))
if is_prime(n):
	print(n, "is a prime number")
else:
	print(n, "is not a prime number")'''


#program to count the number of primes in a given list 
def prime(n,i=2):
	if n<2:
		return False
	elif i==(n//2)+1:
		return True
	elif n%i==0:
		return False
	else:
		return prime(n,i+1)
a=list(map(int,input().split()))
c=0
for i in a:
	if prime(i):
		c=c+1
print(c)		
