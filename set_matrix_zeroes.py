matrix=[[1,0,4],[1,9,0],[0,2,0]]
n=len(matrix)
m=len(matrix[0])
for row in matrix:print(row)
m_rows=[False]*n
m_cols=[False]*m
for i in range(n):
  for j in range(m):
    if (matrix[i][j]==0):
      m_rows[i]= True
      m_cols[j]=True
#update 0, where marked Rows and cols
for i in range(n):
  for j in range(m):
    if (m_rows[i]==True or m_cols[j]==True):
      matrix[i][j]=0
print()
for row in matrix:print(row)