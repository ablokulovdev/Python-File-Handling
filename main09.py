
import json

def get_user():
    name = input("name: ")
    age = input("age: ")
    
    return {
        "name":name,
        "age": age
    }
    
def add_user(user:dict):
    
    users = [user]
    
    with open("students.json","w") as f:
        
        json_str = json.dumps(user,indent=2)
    
        f.write(json_str)
        
def read_file():
    
    with open("Input/test.json") as f:
        content = f.read()
        
        if content :
            return json.loads(content)
        
        else:
            return []
        
def write_file(users:list[dict]):
    
    with open("student.json","w") as f:
        json.dump(users, f, indent=2)

def main():
    users = read_file()
    user = get_user()
    
    users.append(user)
    
    write_file(users)
    
    
    
    
if  __name__ == "__main__":
    
    main()