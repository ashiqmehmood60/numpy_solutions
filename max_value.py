num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))

max_value = num1

if(max_value > num2) and (max_value > num3):
    print("The maximum value is:", max_value)
elif(num2 > max_value) and (num2 > num3):
    max_value = num2
    print("The maximum value is:", max_value)
else:   
     max_value = num3
     print("The maximum value is:", max_value)