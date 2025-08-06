'''def reverse_array(arr, start, end):
    if start >= end:
        return
    arr[start], arr[end] = arr[end], arr[start]
    reverse_array(arr, start + 1, end - 1)
n = int(input())
arr = list(map(int, input().split()))
reverse_array(arr, 0, n - 1)
print(*arr)


n = int(input())
arr = list(map(int, input().split()))
zero_count = 0
positive_count = 0
negative_count = 0
for num in arr:
    if num == 0:
        zero_count += 1
    elif num > 0:
        positive_count += 1
    else: 
        negative_count += 1
print(zero_count, positive_count, negative_count)'''

n = int(input())
arr = list(map(int, input().split()))
freq = {}
for num in arr:
    freq[num] = freq.get(num, 0) + 1
unique_elements = []
for num in arr:
    if freq[num] == 1 and num not in unique_elements:
        unique_elements.append(num)
print(' '.join(map(str, unique_elements)))