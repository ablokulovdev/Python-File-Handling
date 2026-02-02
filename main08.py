
import json

with open("Input/test.json") as f:
    
    reader = f.read()
    
    data = json.loads(reader)
    
    mx = max(data,key=lambda x: x["version"])
    
    json_str = json.dumps(mx,indent=4)
    
with open("Output/test.json","w") as json_f:
    json_f.write(json_str)
    
    
    