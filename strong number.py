def strong_number(n):
    total=0
    a=n
    while n>0:
        rem=n%10
        fact=1
        while rem>0:
            fact=fact*rem
            rem=rem-1
        total=total+fact
        n=n//10
    if a==total:
        return("stromg number")
    else:
        return("not a strong number")
n=int(input("enter the number:"))
print(strong_number(n))