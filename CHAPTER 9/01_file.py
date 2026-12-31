'''
Python has a lot of functions for reading, updating, and deleting files
Python uses the open() function to Open a file.

Mode	Meaning
"r"	   Read a file

'''

f = open("file.txt")    # used to open() the file and "r" didn't use because by default "r" mode is active
data = f.read()
print (data)
f.close()               # you must close() the file after opening it