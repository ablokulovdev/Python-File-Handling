from main01 import file_name


with open(file_name) as f:
    
    nums = f.read().split()
    # count = 0
    
    
    # for num in nums:
    #     size = len(num)
        
    #     if size == len("1"):
    #         count += 1
    #         print(f"{count} ta {len} xonalik")
            
    #     # elif size == len("22"):
    #     #     print(f"{count} ta 2 xonalik")
            
    #     # elif size == len("333"):
    #     #     print(f"{count} ta 3 xonalik")
            
    #     # elif size == len("4444"):
    #     #     print(f"{count} ta  xonalik")
            
            
            
    exp = list(
        map(lambda num : f"{num}: {len(num)}-xonna",nums)
    )

    exp.sort(reverse=True)
    
    
    
    print(exp)