import os
import time

print(" Hello There! With this simple python script you can open a specific file!")
time.sleep(1.5)
print("Make sure you open this script on the Folder that have the file!")
time.sleep(1)


#Check if the file exist
while True:
    file_path = input("Enter your file name with the extension (or type 'q' to exit):  ")
    if file_path =='q':
        time.sleep(0.5)
        print("Thanks for testing! I will try to edit this script so you can open a file without copying/paste it on a specific directory!")
        time.sleep(2)
        break
        
    elif not os.path.exists(file_path):
        print(f"Error: The file '{file_path}' doesn't exist!")
        time.sleep(1)
    else:
        if os.name =="nt" :
            os.startfile(file_path)
            time.sleep(0.5)
            print(f"{file_path} is opened successfully!")
            time.sleep(1)
        else:
            os.system(f'open "{file_path}"') 
            time.sleep(0.5)
            print(f"{file_path} is opened successfully!")
            time.sleep(1)  
   