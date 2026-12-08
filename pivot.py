nums=list(map(int,input().split()))
n=len(nums)
pivot_index=-1
for idx in range(n):
  left_sum=0
  right_sum=0
  for i in range(0,idx):left_sum+=nums[i]
  for i in range(idx+1,n):right_sum+=nums[i]
  print("Index:",idx,end=" ")
  print("left_sum:",left_sum,end=" ")
  print("right_sum:",right_sum)
  if(left_sum == right_sum):
    pivot_index=idx
    break
print(pivot_index)
