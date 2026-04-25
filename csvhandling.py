import csv
from pathlib import Path


with open('C:\\Users\\Colin\\Documents\\output.csv', newline='') as f:
    reader = csv.reader(f)
    data = list(reader)



for job in data:
    if len(job) > 0:
        print(Path(job[0]).stem)
    else:
        print('short')
        print(job)
        
        
        
        
