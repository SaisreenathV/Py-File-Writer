from classes import Filetxt,Filebin,FileCSV
from clear import clear_screen

def main():
    clear_screen()
    filetype = int(input("What do you wanna work with today?\n1.Text File\n2.Binary File\n3.CSV File\n4.Exit"))
    if filetype == 1:
        while True:
            filename = input("Please Enter Full Path of file : ")
            if filename.endswith(".txt"):
                break
            else:
                print("Enter a txt file with 'filename.txt' ")
        file = Filetxt(filename)
        file.if_file_exists()
        while True:
            filechoice = int(input("What do you want to do?\n1.Read File\n2.Write File\n3.Clear File\n4.Search In File\n5.Change File\n6.Exit"))
            if filechoice == 1:
                clear_screen()
                file.readfile()
                ok = input("Press enter to continue")
                clear_screen()
            elif filechoice == 2:
                clear_screen()
                file.writefile()
                clear_screen()
            elif filechoice == 3:
                clear_screen()
                file.clearfile()
                clear_screen()
            elif filechoice == 4:
                clear_screen()
                file.searcher()
                ok1 = input("Press Enter to continue")
                clear_screen()
            elif filechoice == 5:
                clear_screen()
                filename1 = input("Enter complete path of file:")
                file = Filetxt(filename1)
                file.if_file_exists()
                clear_screen()
            elif filechoice == 6:
                break
            else:
                print("Invalid Input")
        main()
            
    elif filetype == 2:
        while True:
            filenameb = input("Please Enter Full Path of file : ")
            if filenameb.endswith(".dat"):
                break
            else:
                print("Enter a txt file with 'filename.bin' ")
        fileb = Filebin(filenameb)
        fileb.if_file_exists()
        while True:
            filechoiceb = int(input("What do you want to do?\n1.Read File\n2.Write File\n3.Clear File\n4.Change File\n5.Exit"))
            if filechoiceb == 1:
                clear_screen()
                fileb.readfile()
                ok2 = input("Press enter to continue")
                clear_screen()
            elif filechoiceb == 2:
                clear_screen()
                fileb.writefile()
                clear_screen()
            elif filechoiceb == 3:
                clear_screen()
                fileb.clearfile()
                clear_screen()
            elif filechoiceb == 4:
                clear_screen()
                filenameb1 = input("Enter complete path of file:")
                fileb = Filebin(filenameb1)
                fileb.if_file_exists()
                clear_screen()
            elif filechoiceb == 5:
                break
            else:
                print("Invalid Input")
        main()
            
    elif filetype == 3:
        while True:
            filenamec = input("Please Enter Full Path of file : ")
            if filenamec.endswith(".csv"):
                delimit = input("Please enter the delimiter: ")
                fields = int(input("Please Enter amount of fields"))
                break
            else:
                print("Enter a txt file with 'filename.csv' ")
        filec = FileCSV(filenamec,delimit,fields)
        filec.if_file_exists()
        while True:
            filechoicec = int(input("What do you want to do?\n1.Read File\n2.Write File\n3.Clear File\n4.Search In File\n5.Change File\n6.Exit"))
            if filechoicec == 1:
                clear_screen()
                filec.readfile()
                ok3 = input("Press enter to continue")
                clear_screen()
            elif filechoicec == 2:
                clear_screen()
                filec.writefile()
                clear_screen()
            elif filechoicec == 3:
                clear_screen()
                filec.clearfile()
                clear_screen()
            elif filechoicec == 4:
                clear_screen()
                filec.searcher()
                ok4 = input("Press Enter to continue")
                clear_screen()
            elif filechoicec == 5:
                clear_screen()
                filenamec1 = input("Enter complete path of file:")
                delimitc = input("Please enter the delimiter: ")
                fieldsc = int(input("Please Enter amount of fields"))
                filec = FileCSV(filenamec1,delimitc,fieldsc)
                filec.if_file_exists()
                clear_screen()
            elif filechoicec == 6:
                break
            else:
                print("Invalid Input")
        main()
    elif filetype == 4:
        print('Exiting')
        return
    else:
        print("Invalid Choice")
        
        
if __name__ == "__main__":
    clear_screen()
    main()



