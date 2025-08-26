with open('example') as f:
    calibs = list(map(lambda s: (int(s[0]),tuple(map(int,s[1].split()))),map(lambda line: line.strip().split(': ',1),f)))

def concat(n1,n2):
    return int(str(n1)+str(n2))

def mul_or_add(n,nums):
    if len(nums) > 1:
        return mul_or_add(n*nums[0],nums[1:]) + mul_or_add(n+nums[0],nums[1:]) + mul_or_add(concat(n,nums[0]),nums[1:])
    else:
        return [n * nums[0],n + nums[0],concat(n,nums[0])]

tot = 0
for target,nums in calibs:
    res = mul_or_add(nums[0],nums[1:])

    if target in res:
        tot += target
        print(target,nums)

print(tot)
