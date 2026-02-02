# import io
import csv

file_name = "Input/grades.csv"


  
# file = '''name,score
# name,ali
# score,90

# '''
# csv_file = io.StringIO(file)


with open(file_name,"w") as csv_f:
    
  
    
    fileld_names = ["rank","name","score"]
    
    dict_wret = csv.DictWriter(csv_f, fieldnames=fileld_names)
    
    dict_wret.writeheader()  # -> "rank","name","score" chiqishligi uchun writeheader() ishlatiladi
    
    dict_wret.writerow({
        "rank":1,
        "name": "ali",
        "score": 85
    })
 
 