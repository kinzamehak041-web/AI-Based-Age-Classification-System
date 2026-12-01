password=(input("please Enter your password"))
length=len(password)
if length==0:
    print("kindly enter password")
elif length <=5:
    print("Weak password")
    print("length of your password is: ",length)
elif  length <=8:
    print("Medium password")
    print("length of your password is: ",length)
elif length>8:
    print("strong password")
    print("length of your password is: ",length)

