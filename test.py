# try:
#     a = int(input("Enter the first number: "))
#     b = int(input("Enter the second number: "))
#     c = a / b
#     print(c)
  
# except:
#     print("ділити на 0 не можна" ) 
          

# while True:
#     try:
#         passw = input("введіть пароль     ")
#         if len(passw) < 8:
#             raise ValueError("ваш пароль містить меньше 8 символів")
#     except ValueError as e:           
#         print(e)
#     else:
#         break


while True:
    try:
        a = int(input("Enter the first number: "))
        b = int(input("Enter the second number: "))
        c = input("operaiton: +, -, *, /: ")
        
        l = 0
        if c == "+" :
            l = a + b
        if c == "-" :
            l = a - b
        if c == "*" :
            l = a * b
        if c =="/" :
            l = a / b
        print(l)
        d = int(input("Enter 1 or 2: "))
        if d == 2:
            break 

    except Exception as e:
        print(e)
    
        

    
          




 

         