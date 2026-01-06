'''with open("Python.txt","r") as file:
    data = file.readlines()
    for line in data:
        word = line.split()
        print(word)

file.close() 


import os
if os.path.exists("Pyn.txt"):
    print("File exists!!")
else:
    print("The file doesnt exist")
file.close()'''



"""new_file = open('New_File.txt','x')
new_file.close()

import os
print("Checking if file exists........................................")
if os.path.exists("New_File.txt"):
    print("File exists!!")
else:
    print("The file doesnt exist")

my_file = open("my_file.txt","w")
my_file.write("Hi!!!!!!!! I'm Blu and I am a 1 yr old")
my_file.close()
"""
"""os.remove('eh.txt')"""

#os.rmdir('wquuuuuuytjfgsrhd')

outputFile = open('New_File.txt','w')
inputFile = open('Python_2.txt','r')

lines_seen_so_far = set()
print("Eliminating duplicate lines................................")
for line in inputFile:
    if line not in lines_seen_so_far:
        outputFile.write(line)
        lines_seen_so_far.add(line)

inputFile.close()
outputFile.close()