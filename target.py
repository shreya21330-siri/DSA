# 2 sum
# arr=[2,3,5,9,17]
# target=12
# for i in range(len(arr)):       we have to take the complete len 2 is i and 3 is j 
#     for j in range(i+1,len(arr)):   we took i+1 cuz we have to go to next one
#      if arr[i]+arr[j]==target:     eg 2+3=12 no so next 2+5 so on next 3+9=12 so we get indexing value 1,3
#       print(i,j)

# sum of 3 values equals to target
# arr=[2,5,7,8,12,9]   2 is i value 5 is i+1 7 is i+2 or j+1
# target=15
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#      for k in range(j+1,len(arr)):   instead of j+1 we can take i+2 also
#       if arr[i]+arr[j]+arr[k]==target:
#        print(i,j,k)

# arr=[1,2,3,5]
# for i in range(1,5):
#     if i not in arr:
#      print(i)

arr=[1,2,3,5]
sum=0
for i in range(len(arr)):
 sum=sum+i
n=5
totalsum=n*(n+1)//2
missing=totalsum-sum
print(i)

