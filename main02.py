from main01 import file_name

with open(file_name) as f:
    
    nums = f.read().split()
    
    # max_num = max(
    #     nums,key=int
    # )
    # print(max_num)
    
    max_num = None
    for num in nums:
        if max_num is None:
             max_num = int(num)
        elif max_num < int(num):
            max_num = int(num)
            
    # print(max_num)
    
    # max_num = int(nums[0])
    # for num in nums:
    #     if max_num < int(num):
    #         max_num = int(num)
            
with open("Output/number_max.txt","w") as f:
    
    f.write(str(max_num))