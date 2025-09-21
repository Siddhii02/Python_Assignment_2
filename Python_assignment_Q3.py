# 3.Write to a File
# Write a program to create a text file and write some content to it.
# Using file functions like write and open.

with open("sample.txt","w")as file:
    file.write("hello this is my 3rd question inassignment. \n")
    file.write("I am learning python file handling.\n")

print("File created and written successfully")