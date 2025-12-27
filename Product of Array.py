# def product_except_self(nums):
#     n = len(nums)
#     output = [1] * n

#     prefix = 1
#     for i in range(n):
#         output[i] = prefix
#         prefix *= nums[i]

#     suffix = 1
#     for i in range(n - 1, -1, -1):
#         output[i] *= suffix
#         suffix *= nums[i]

#     return output

# nums = [1, 2, 3, 4]
# print(product_except_self(nums)) 
# 

a=[1,2,3,4,5]
b =[]
for index ,num in enumerate(a):
    ans=1
    for i in range(index+1,len(a),1):
        ans*=a[i]
    for j in range(index-1,-1,-1):
        ans*=a[j]
    b.append(ans)
print(b)