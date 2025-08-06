arr=list(map(int,input("---->>>").split()))
l,r=0,len(arr)-1
k=0
while k<=r:
    if arr[k]==0:
        arr[l],arr[k]=arr[k],arr[l]
        l+=1
        k+=1
    elif arr[k]==2:
        arr[r],arr[k]=arr[k],arr[r]
        r-=1
    elif arr[k]==1:
        k+=1
print(arr)
