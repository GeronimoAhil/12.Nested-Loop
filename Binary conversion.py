num=int(input("Enter a number: "))
x=num
z=" "
while x>0:
    if num >=1:
        x=(num // 2)
        z=str(num%2)+z
        num=x
print("The binary value is: ", z)