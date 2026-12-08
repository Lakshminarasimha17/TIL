nums=list(map(int,input().split()))
n=len(nums)

#Approach -1 -O(nlogN)-1l
nums.sort()
missingNumber=n
for i in range(n):
  if i!=nums[i]:
    missingNumber=i
    break
print("Missing Number is:",missingNumber)

#Approach 2 - O(N)
actual_sum=(n*(n+1)//2)
curr_sum=sum(nums)
print("Missing number is:",actual_sum - curr_sum)