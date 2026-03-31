a=float(input("Введи число="))
b=float(input("Введи число="))
o=input("Выбери тип операции (+,-,*,/):")
if o == "+" : 
    print(a+b)
elif o == "-" :
    print(a-b)
elif o == "*" :
    print(a*b)
elif a == 0 :
    print(a/b)
elif o == "/" :
    if b == 0 :
        print("Нельзя делить на ноль")
    else:
        print(a/b)
else:
    print("Операция прошла не успешна. Можно использовать только +,-,*,/")
        
