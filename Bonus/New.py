files = ["1.max.txt","2.table.py","3.Presententations.txt"]
i=1

for file in files:
    file = file.replace('.','-',1)
    print(f"{i}. {file}")
    i = i+1