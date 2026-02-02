
file_name = "Input/numberic.txt"

with open(file_name) as f:
    
    
    numbers_list = f.read().split()
    
    nums = list(map(lambda number_str: int(number_str),numbers_list))
    
    result_count = 0
    
    for num in nums:
        result_count += num
        
    
        
    
with open("Output/number_answer.txt","w")  as f:
    run = f.write(str(result_count))
      


        
