def goodDay(name, ending = "Thank you!"):
    print("Good Day, "+ name)              # you can also use "f" string for this print(f"Good Day, {name}")
    print(ending)

goodDay("Ritesh" , "Thanks")
goodDay("Ritesh")                 # if you provide string after name then it will print it otherwise it gonna print the default value "Thank You!"
