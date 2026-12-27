"Write a python function which converts inches to cms."

def converter(n):
    if (n == 0):
        return ""
    n = n * 2.54
    return n

n = int(input("Enter in Inches: "))
print(f"Value in Centimeters: {converter(n)}")
