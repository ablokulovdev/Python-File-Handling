from main01 import file_name

with open(file_name) as f:
    
    
    nums = f.read().split()
    
    # max_num = max(nums, key=int)
    
    max_num = nums[0]
    
    for num in nums:
        
        if int(num) > int(max_num):
            max_num = int(num)
   
    print(max_num)