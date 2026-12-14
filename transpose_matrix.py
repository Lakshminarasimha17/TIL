matrix=[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
n=len(matrix)
m=len(matrix[0])
for i in range(n):
  print(matrix[i])
result=[]
for j in range(m):
  row=[]
  for i in range(n):
    row.append(matrix[i][j])
  result.append(row)
print()
for i in range(m):
  print(result[i])