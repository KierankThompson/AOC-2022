with open("problem9.txt", 'r') as f:
    lines = f.read().splitlines()

ans = 0


def checkZeros(array):
    for ele in array:
        if ele != 0:
            return True
    return False

for line in lines:
    nums = [[int(num) for num in line.split(" ")]]
    i = 0
    while checkZeros(nums[i]):
        nums.append([nums[i][j] - nums[i][j-1] for j in range(1,len(nums[i]))])
        i += 1
    nums[i].insert(0, 0)
    for k in range(i-1,-1,-1):
        nums[k].insert(0, nums[k][0] - nums[k+1][0])
    ans += nums[0][0]
    
print(ans)
