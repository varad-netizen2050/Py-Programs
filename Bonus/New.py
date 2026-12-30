files = ["max.txt","table.py","Presententations.txt"]
files.sort()

for index,file in enumerate(files):
    print(f"{index+1}. {file.capitalize()}")