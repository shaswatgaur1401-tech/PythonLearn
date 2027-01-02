'''Write a program to read the text from a given file ‘poem.txtʼ and find out whether it
contains the word ‘twinkleʼ.'''


f = open('poem.txt', 'r')

content = f.read()

if ('twinkle' in content):
    print("The word 'twinkle' is present in the file.")

else:
    print("The word 'twinkle' is not present in the file.")

f.close()