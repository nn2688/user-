#for odd or even 
a=int(input("Enter your number to check odd or even: "))
def even_odd():
    if a%2==0:
        print(a,"is an even number")
    else:
        print(a,"is an odd number")
even_odd()
#for positive number
b=int(input("Enter your to check positive or negative : "))
def pos_neg():
    if b>0:
        print(b,"is a positive number")
    else:
        print(b,"is a negative numebr")
pos_neg()
#for square number
c=int(input("Enter your number to check square: "))
def sqr_num():
    print(c**c)
sqr_num()

#for cube number
d=int(input("Enter your number to check cube: "))
def cube_num():
    print(d*d*d)
cube_num()