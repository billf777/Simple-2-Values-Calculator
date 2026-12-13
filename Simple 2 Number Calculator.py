while True:
    n1=int(input("first number: "))
    operation=input("which operation? (+ - * / %): ")
    n2=int(input("second number: "))

    if operation=='+':
        print(n1+n2)
    elif operation=='-':
        print(n1-n2)
    elif operation=='*':
        print(n1*n2)
    elif operation=='/':
        print(n1/n2)
        if n2==0:
            print("cant divide by 0")
    elif operation=='%':
        print(n1%n2)
    else:
        print("invalid")

    again=input("do you want to do another calculation? (y/n): ")
    if again=='y':
        continue
    else:   
        break