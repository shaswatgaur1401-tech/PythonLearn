"Write a recursive function to calculate the sum of first n natural numbers."

'''
sum(1) = 1
sum(2) = 1 + 2
sum(3) = 1 + 2 + 3
sum(4) = 1 + 2 + 3 + 4
sum(5) = 1 + 2 + 3 + 4 + 5

sum(n) = 1 + 2 + 3 + 4 + .... + n-1 + n
sum(n) = sum(n-1) + n                            # we gonna use this formula for finding sum of n natural numbers

'''

def sum(n):
    if n == 1:
        return 1                                       # we should give the  base condition in recursion like this
    return sum(n-1)+n

n = int(input("Enter the number: "))
print(f"sum of first {n} natural numbers: {sum(n)}")     # we used {n} to get the number in return that we have entered 
                                                         # 'sum(n)' is the call function 