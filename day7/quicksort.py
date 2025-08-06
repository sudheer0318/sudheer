def quick(a):
    if len(a)<2:
        return a
    pivot=a[len(a)//2]
    left=[i for i in a if i<pivot]
    mid=[i for i in a if i ==pivot]
    right=[i for i in a if i>pivot]
    return quick(left)+mid+quick(right)
a=list(map(int,input().split()))
print(*quick(a))  # Print the sorted array in a single line separated by spaces



































