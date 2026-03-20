import pickle,csv,os

class Filetxt:
    def __init__(self,filename):
        self.filename = filename
        
    def readfile(self):
        with open(self.filename,"r") as f:
            lines = f.readlines()
        print(f"File Name : {f.name}")
        print(f"Number of lines in file : {len(lines)}")
        print("--------------------Content--------------------")
        for i in range(len(lines)):
            print(f"{i+1}.{lines[i]}",end = "")
            
    def if_file_exists(self):
        if not os.path.exists(self.filename):
            open(self.filename, 'w').close() 
        return True
    
    def clearfile(self):
        with open(self.filename,"w"):
            pass
        print("File has been cleared")
        
    def writefile(self):
        print("Keep writing lines by pressing enter and type '@End Type File' to stop typing\nIf '@End Type File is found in a line , that line will not be written in the file' ")
        lines = []
        while True:
            line = input("")
            if line.strip().lower() == '@end type file':
                break
            lines.append((line + "\n"))
        with open(self.filename,"a") as f:
            f.writelines(lines)
        return True
    
    def changeline(self,lineno):
        with open(self.filename,"r") as f:
            lines = f.readlines()
        if lineno > len(lines) and lineno > 0:
            print("Not Possible")
            return False
        newcontent =input("Enter changed Content:\n")
        lines[lineno - 1] = (newcontent + "\n")
        with open(self.filename,"w") as f:
            f.writelines(lines)
    
    def searcher(self):
        with open(self.filename,"r") as f:
            lines = f.readlines()
        searchfor = input("Enter a word/line you want to search for , Result is all lines containing that word")
        for i in range(len(lines)):
            if searchfor.lower() in lines[i].lower().split():
                print(f"{i+1}.{lines[i]}",end = "")
        return True
    

class Filebin(Filetxt):
    def __init__(self,filename):
        super().__init__(filename)
        
    def clearfile(self):
        with open(self.filename,"wb"):
            pass
        print("File has been cleared")
        
    def writefile(self):
        print("Keep writing lines by pressing enter and type '@End Type File' to stop typing\nIf '@End Type File is found in a line , that line will not be written in the file' ")
        lines = []
        while True:
            line = input("")
            if line.strip().lower() == '@end type file':
                break
            lines.append(line)
        with open(self.filename,"ab") as f:
            for lineb in lines:
                pickle.dump(lineb,f)
                
    def readfile(self):
        
        lines = []
        with open(self.filename,"rb") as f:
            while True:
                try:
                    data = pickle.load(f)
                    lines.append(data)
                except EOFError:
                    print("Finished Reading")
                    break
        
        print("--------------------Content--------------------")
        for line in lines:
            print(line)
            
class FileCSV(Filetxt):
    
    def __init__(self, filename,delimit,fields):
        super().__init__(filename)
        self.delimit = delimit
        self.fields = fields
        
    def readfile(self):
        lines = []
        with open(self.filename,"r",) as f:
            reader = csv.reader(f,delimiter = self.delimit)
            for line in reader:
                lines.append(line)
        print(f"Number of records : {len(lines)}")
        print("--------------------Content--------------------")
        for _ in range(len(lines)):
            print(f"{_+1}.{lines[_]}")
        
    def writefile(self):
        records = int(input("Enter amount of records you want to enter : "))
        buffer = [] 
        for j in range(records):
            list1 = []  
            for i in range(1, self.fields + 1):
                data = input(f"Enter data for field {i}: ")
                list1.append(data)
                
            buffer.append(list1) 
            print(f"Record {j+1} added to buffer.")

        with open(self.filename, "a", newline='') as f: 
            writer = csv.writer(f, delimiter=self.delimit)
            writer.writerows(buffer) 
            
    def changeline(self):
        lineno = int(input("Enter line you want to search: "))
        lines = []
        with open(self.filename,"r",) as f:
            reader = csv.reader(f,delimiter = self.delimit)
            for line in reader:
                lines.append(line)
        newdata = []
        for i in range(1, self.fields + 1):
            data = input(f"Enter data for field {i}: ")
            newdata.append(data)
        lines[lineno-1] = newdata
        with open(self.filename, "w", newline='') as f: 
            writer = csv.writer(f, delimiter=self.delimit)
            writer.writerows(lines)
            
    def searcher(self):
        fieldno = int(input("Enter field number you want to search in:"))
        lines = []
        with open(self.filename,"r",) as f:
            reader = csv.reader(f,delimiter = self.delimit)
            for line in reader:
                lines.append(line)
        searchfor = input(f"Enter data to search for in field {fieldno}")
        for line in lines:
            if line[fieldno-1] == searchfor:
                print(line)

                




               