from main01 import file_name


with open(file_name) as f:
    
    nums = f.read().split()
    
    # toq_son = list()
    # juft_son = list()
    
    # for num in nums:
        
    #     num = int(num)

    #     if num % 2 == 0:
    #         juft_son.append(num)
    #     else:
    #         toq_son.append(num)
            
            
    # juft_son.sort()
    # toq_son.sort() 
    
    
    
    evens = list(filter(lambda num: int(num) % 2 == 0,nums) )
    
    text = ",".join(evens)
    
            
with open("Output/add_even_num.txt","w") as f:
    
    f.write(f"juft son: {text}")
        
