def fibonacci_series(n):
    series = []
    a, b = 0, 1
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series
num_terms = int(input("Enter the number of terms: "))
print(fibonacci_series(num_terms))



def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1): 
            a, b = b, a + b
        return b
n = int(input())
print(fibonacci(n))








#Given a sorted array A, containing N integers. Calculate and print their Mean, Median and Mode.
#For both the Mean and Median, display the values with precision up to two decimal places.
#Print the first Mode that you encounter from the left hand side.
n= int(input())
A = list(map(int, input().split())) 
from collections import Counter
def calculate_mean(arr):
    return sum(arr) / len(arr)
def calculate_median(arr):
    n = len(arr)
    if n % 2 == 1:
        return arr[n // 2]
    else:
        return (arr[n // 2 - 1] + arr[n // 2]) / 2
def calculate_mode(arr):
    frequency = Counter(arr)
    mode = arr[0]
    for num in arr:
        if frequency[num] > frequency[mode]:
            mode = num
    return mode 
mean = calculate_mean(A)
median = calculate_median(A)
mode = calculate_mode(A)
print(f"{mean:.2f}")
print(f"{median:.2f}")
print(f"{mode}")