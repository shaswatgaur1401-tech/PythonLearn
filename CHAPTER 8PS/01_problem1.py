" Write a program using functions to find greatest of three numbers "

def greatest(a, b, c):
    if(a>b and a>c):        # 'and' used to check both conditions must be TRUE
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c

a = float(input("Enter your number: "))    
b = float(input("Enter your number: "))    
c = float(input("Enter your number: "))

print(f"The greatest number is: {greatest(a, b, c)}")