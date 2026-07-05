from pathlib import Path
import shutil
def readAndPrintAllFilesAndFolders():
    p = Path('.')

    for i, item in enumerate(p.rglob('*')):
        print(f"{i}: {item}")

def createFolder():
    try:
        readAndPrintAllFilesAndFolders()

        name = input("provide the name of the folder : ")
        p = Path(name)
        if p.exists() :
            print("----------------------------")
            print("A file or folder with this name already exists.") 
            print("----------------------------")         
        else :
            p.mkdir()
            print("----------------------------")
            print(" Folder created successfully")
            print("----------------------------")

    except Exception as err :
        print(f"Error occured as : {err}")

def deleteFolder():
    try:
        readAndPrintAllFilesAndFolders()
        name = input("provide the name of the folder : ")
        p = Path(name)
        if p.exists() and p.is_dir():
            shutil.rmtree(p)
            print("----------------------------")
            print(" Folder deleted successfully")
            print("----------------------------")
        else: 
            print("----------------------------")
            print("     Invalid Input!!        ")
            print("----------------------------")
    except Exception as err :
        print(f"Error occured as : {err}")

        

def createFile():
    try:
        readAndPrintAllFilesAndFolders()

        name = input("provide the name of the file : ")
        p = Path(name)
        if p.exists() :
            print("----------------------------")
            print("A file or folder with this name already exists.")   
            print("----------------------------")         
        else :
            with open(p, "x") as fs:
                fs.write("")
            print("----------------------------")
            print("  File created successfully ")
            print("----------------------------")
    except Exception as err :
        print(f"Error occured as : {err}")

def readFile():
    try:
        readAndPrintAllFilesAndFolders()
        name=input("Provide file name : ")

        p=Path(name)

        if p.exists() and p.is_file() :
            with open(p, "r") as fs:
                print(fs.read())
        else :
            print("----------------------------")
            print("      Invalid Input         ")
            print("----------------------------")
    except Exception as err :
        print(f"Error occured as : {err}")

def updateFile():
    try:
        readAndPrintAllFilesAndFolders()
        name=input("Provide file name : ")
        p=Path(name)
        print("----------------------------")
        print("for updating name press 1 : ")
        print("for overwriting the file press 2 : ")
        print("for appending something in the file press 3 : ")
        print("----------------------------")

        if p.exists() and p.is_file() :
            a = 0
            try:
                a = int(input("What do you want to do: "))
            except ValueError:
                print("----------------------------")
                print("Please enter a valid number.")
                print("----------------------------")
            if a == 1 :
                data = input("provide new name : ")
                new_path = Path(data)

                if new_path.exists():
                    print("----------------------------")
                    print("A file or folder with this name already exists.")
                    print("----------------------------")
                else:
                    p.rename(new_path)
                    print("----------------------------")
                    print(" Name updated successfully. ")
                    print("----------------------------")
            elif a == 2 :
                with open(p, "w") as fs:
                    data = input("provide the content to overwrite : ")
                    fs.write(data)
                print("----------------------------")
                print("File overwritten successfully")
                print("----------------------------")
            elif a == 3 :
                with open(p, "a") as fs:
                    data = input("provide the content to append : ")
                    fs.write(data)
                print("----------------------------")
                print("Content appended successfully")
                print("----------------------------")
            else :
                print("----------------------------")
                print("      Invalid Input!!       ")
                print("----------------------------")
                
        else :
            print("----------------------------")
            print("       Invalid Input        ")
            print("----------------------------")
    except Exception as err :
        print(f"Error occured as : {err}")

def deleteFile():
    try:
        readAndPrintAllFilesAndFolders()
        name=input("   Provide file name :   ")

        p=Path(name)

        if p.exists() and p.is_file() :
            p.unlink()
            print("----------------------------")
            print(" File deleted successfully. ")
            print("----------------------------")
        else :
            print("----------------------------")
            print("        Invalid Input       ")
            print("----------------------------")
    except Exception as err :
        print(f"Error occured as : {err}")


while True :
    print("----------------------------")
    print("for creating a folder print 1 : ")
    print("for deleting folder press 2 : ")
    print("for creating a file press 3 : ")
    print("for reading a file press 4 : ")
    print("for updating a file press 5 : ")
    print("for deleting a file press 6 : ")
    print("press 0 to exit : ")
    print("----------------------------")

    a = 0
    try:
        a = int(input("What do you want to do: "))
    except ValueError:
        print("----------------------------")
        print("Please enter a valid number.")
        print("----------------------------")
    if a == 1 :
        createFolder()
    elif a == 2 :
        deleteFolder()
    elif a == 3 :
        createFile()
    elif a == 4 :
        readFile()
    elif a == 5 :
        updateFile()
    elif a == 6 :
        deleteFile()
    elif a == 0 :
        break
    else :
        print("----------------------------")
        print("       Invalid input        ")
        print("----------------------------")

print("----------------------------")
print("        Thank You!!         ")
print("----------------------------")