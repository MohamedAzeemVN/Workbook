# Given an integer array nums of size n, return the number with the value closest to 0 in nums.
# If there are multiple answers, return the number with the largest value.
# Example 1:
# Input: nums = [-4,-2,1,4,8]
# Output: 1
# Thus, the closest number to 0 in the array is 1.
# Example 2:
# Input: nums = [2,-1,1]
# Output: 1
# Explanation: 1 and -1 are both the closest numbers to 0, so 1 being larger is returned.

lst=[]
n=int(input("enter size of array"))
print("enter elements of array")
for j in range(1,n+1):
    nums=int(input())
    lst.append(nums)
print(lst)
c=lst[0]
for i in lst:
    if abs(i)<abs(c):
        c=i
    elif abs(i)==abs(c):
        if c<i:
            c=i
print(c)

