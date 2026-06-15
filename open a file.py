import os
import time

print(" Hello There! With this simple python script you can open a specific file!")
time.sleep(1.5)
print("Make sure you open this script on the Folder that have the file!")
#File that you want to open.
file_path = input("Enter your file name with the extension: \n ===>")

#Check if the file exist
if not os.path.exists(file_path):
    print(f"Error: The file '{file_path}' doesn't exist!")
else:
    if os.name =="nt" :
        os.startfile(file_path)
    else:
        os.system(f'open "{file_path}"')   
input("Press Enter to exit")        