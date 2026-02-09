#import sqlite3  module to work with SQLite database
import sqlite3

#import os module to interact with the operating system
#(files,directories,filesystem traversal)
import os
import sys
import time

#==============================
#Database setup
#=============================

#Create or (open) SQlite database files.db
#If the file does not exist, it will be created automatically

conn = sqlite3.connect("files.db")

#Create a cursor object to execute the SQL command
cursor = conn.cursor()

#Create a table to store information
#IF NOT EXISTS prevents an error if the table already exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS files(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        content TEXT

)
""")

#Save (commit) the changes to the database
conn.commit()

#===========================================
#Function: Load files into database
#==========================================

def load_files():
        #Ask the user to enter the directory path
        #VULNERABILITY: User can enter ANY directory path
        directory =input("Enter directory path to load files from: ")

        #List all the files and folders in the given directory

        for file in os.listdir(directory):
            #Build the full file path using string concatenation
            #VULNERABILITY: Unsafe path handling
            file_path=directory+"/"+file

            #Check if the current item is a file(not a directory)
            if os.path.isfile(file_path):

                #Open the file in read in read mode
                #(errors=ignore) suppresses encoding errors (hides issues)
                try:
                    with open(file_path,"r",errors="ignore") as f:

                        #Read the entire file content in memory
                        content=f.read()


                        #Build an SQL INSERT query using string formatting
                        #VULNERABILITY: SQL Injection risk
                        query =f"INSERT INTO files (filename,content) VALUES('{file}','{content}')"

                        #Execute the SQL query
                        cursor.execute(query)

                        #Save the changes to the database
                        conn.commit()

                        #Inform the user that the file was loaded
                        print(f"[+] Loaded {file}")
                except PermissionError:
                    #skip files we are not allowed to read
                    print(f"[-] Permission denied: {file_path}")
                except Exception as e:
                    #Catch any other unexpected error
                    print(f"[-] Error reading {file_path}:{e}")


#==============================================
#Function:Search files by name
#==============================================

def search_string():
        #Ask the user for a keyword
        #VULNERABILITY: No input validation
        keyword = input("Enter search string: ")
        
        #Hardcoded root directory
        #VULNERABILITY: Unrestricted file access
        search_root="/"
        print("\nMatching files:\n")
        
        #Recursively walk through the filesystem starting from the root
        #This visits every directory and subdirectory

        for root,dirs,files in os.walk(search_root):

            #Loop through all the files found in the current directory
            for file in files:

                #Check if the keyword exists in the filename
                #Case-senstive and unfiltered
                if keyword in file:

                    #Print the full path of the matching file
                    #VULNERABILITY:Information Disclosure
                    print(os.path.join(root,file))
            

#================================================
#Function:Menu System
#================================================

def menu():
    #Infinite loop to keep the program running
    while True:
        print("\n===Simple Insecure Search Engine===")
        print("1.Load files into the database")
        print("2.Search files by name")
        print("3.Exit")

        #Read user choice
        #VULNERABILITY: eval() allows arbitrary code execution
        choice = eval(input("Choose option: "))
                          
        #If user selects option 1, load files.
        if choice == 1:
            load_files()

        #if user selects options 2, search files by name.
        elif choice==2:
            search_string()

        #If user selects option 3, exit the program.
        elif choice==3:
                closing_animation()
                break
        #Handle invalid menu choices
        else:
            print("Invalid option selected. Please select again")



#=================================================
#Function: Closing program animation
#=================================================

def closing_animation():
    message = "***EXITING PROGRAM***"
    #print characters one by one
    for char in message:
        sys.stdout.write(char + " "  )
        sys.stdout.flush()
        time.sleep(0.1)#delay between characters
    print()#Move to next line



#=================================================
#Program entry point
#=================================================

#Start the menu-driven program
menu()

    
