# Pradip : Program to swap numbers back to front

a = int(input("Enter the two digit number : "))

if (a<10) or (a>100):
    print("Invalid number")
else :
    b = a//10
    c = a % 10
    d = c * 10
    e = d + b
    print("Here is your swaped number: ",e)