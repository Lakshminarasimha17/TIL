def partition(A,left,right):
    pivot=A[left]
    i=left
    j=right+1
    while True:
        i+=1
        while i<=right and A[i]<pivot:
            i+=1
        j-=1
        while A[j]>pivot:
            j-=1
        if i>=j:
            break
        A[i],A[j]=A[j],A[i]
    A[left],A[j]=A[j],A[left]
    return j
def quicksort(A,left,right):
    if left<right:
        pivot=partition(A,left,right)
        quicksort(A,left,pivot-1)
        quicksort(A,pivot+1,right)
A=[4,5,3,1,2]
print("orginal array",A)
quicksort(A,0,len(A)-1)
print("sorted array",A)
