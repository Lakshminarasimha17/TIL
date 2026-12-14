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

#matrix input if given one by one
n1=int(input())
m1=int(input())
matrix2=[]
for i in range(n1):
  row =[]
  for j in range(m1):
    ele=int(input())
    row.append(ele)
  matrix2.append(row)
print(matrix2)

# sum of elemets in 2D matix
total=0
for i in range(n):
  for j in range(m):
    total =total+matrix[i][j]
print(total)
