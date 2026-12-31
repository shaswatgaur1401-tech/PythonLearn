st = "\nHey Ritesh you're so cool"

f = open("myfile.txt" , "a")       # "a" means append mode is ON

f.write(st)                        # now it add the string which is written under "st" into the located file number of times you RUN it

f.close()