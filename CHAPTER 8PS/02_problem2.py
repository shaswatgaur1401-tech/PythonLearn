" Write a python program using function to convert Celsius to Fahrenheit "

def converter(c):           # Rule: def() ke parentheses () mein wahi values (parameters) likhte hain jo function ko bahar se input ke roop mein receive karni hoti hain yaha ke case mein jo 'c' hai
    f = (c * 9/5) + 32      
    return f                # 'f' return ho raha hai

c = float(input("Enter temperature in °C: "))

print(f"{converter(c)}°F")      # here we called the function 'converter(c)'
