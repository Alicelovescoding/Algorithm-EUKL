
a = int(input("Erste Zahl: "))
b = int(input("Zweite Zahl: "))

def ggT(a,b):
    while b!= 0:
        r = a % b
        a = b
        b = r
    return a 

print(ggT(a,b) )

