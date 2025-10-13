import sys

def swap(nums, index1, index2):
    nums[index1], nums[index2] = nums[index2], nums[index1]
    
    return nums

def max_permutation(n, k, nums):    
    num_permutations = 0
    
    for i in range(n):
        if num_permutations == k:
            break
                    
        curr_max = max(nums[i:])
        
        if nums[i] == curr_max:
            continue
        
        max_index = nums.index(curr_max)
        nums = swap(nums, max_index, i)
        num_permutations += 1
        
    return f'{' '.join(map(str, nums))}\n'


def main():
    results = ""
    for line in sys.stdin:
        n, k = map(int, line.split())
        nums = list(map(int, sys.stdin.readline().split()))
        
        results += max_permutation(n, k, nums)
              
    print(results.strip())
    
if __name__ == "__main__":
    main()