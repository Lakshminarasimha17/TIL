#sum from 1 to N
N=5
if N<=0:
    print("Invalid")
i=1
sum=0
while i<=N:
    sum=sum+i
    i+=1
    
print(sum)

# sum of digits
N=472 
if N<=0:
    print("Invalid")
sum=0
while N>0:
    digit=N%10
    sum=sum+digit
    N=N//10
print(sum)