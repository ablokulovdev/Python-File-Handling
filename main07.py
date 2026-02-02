import json

with open("Input/student.json") as f:
    
    reader = f.read()
    
    data = json.loads(reader) #-> json formatni shunchaki dictga ogirib oladi
    
    mx = sorted(data,key=lambda mx : mx['score'])
    
    json_str = json.dumps(mx,indent=4) #-> dict json formatga o'tkarib beradi, {##Indent 4 ## enter tawlab beradi beradi chiroyli format qilib beradi}
    
with open("Output/main07.json","w") as f:
    
    f.write(json_str)
    
    