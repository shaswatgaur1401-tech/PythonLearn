'''
Mode	Meaning
"w"	   Write (overwrites existing content)
'''

st = "Hey Ritesh you're so cool"
f = open("myfile.txt" , "w")      # we opened the write mode  
f.write(st)
f.close()                         # now after running this code you'll see it cretes a file named "myfile.txt"
                                  