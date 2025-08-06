'''N, M = map(int, input().split())
image = [list(map(int, input().split())) for _ in range(N)]#reads the matrix m*n
for row in image:
    flipped_inverted = [1 - x for x in row[::-1]]# used for replaicg 1 as 0 and 0 as 1
    print(*flipped_inverted) #print the final output in the required format * is used for to print space between the output'''






'''# write a program for bubble sort
n=list(map(int, input().split()))
for i in range(len(n)):
    for j in range(0, len(n)-i-1):
        if n[j] > n[j+1]:
            n[j], n[j+1] = n[j+1], n[j] 
    print(*n)  # Print the sorted array in a single line separated by spaces   '''    

'''# write a program for selection sort
a = list(map(int, input().split()))
for i in range(len(a)):
    m=i
    for j in range(i+1,len(a)):
        if a[j]< a[m]:
            m=j
    a[i], a[m] = a[m], a[i]  # Swap the found minimum element with the first element
print(*a)  # Print the sorted array in a single line separated by spaces    '''

'''#write a program for insertion sort
a = list(map(int, input().split()))
for i in range(1, len(a)):
    key = a[i]
    j = i - 1
    while j >= 0 and key < a[j]:
        a[j + 1] = a[j]
        j -= 1
    a[j + 1] = key
print(*a)'''

'''
#implement binary search
a=list(map(int,input().split()))
s=int(input())'''
