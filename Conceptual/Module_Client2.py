import Arithmatic as AR

def main(): 
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Result = AR.Addition(Value1, Value2)
    print("Addition is : ", Result)

    
    Result = AR.Substraction(Value1, Value2)
    print("Substraction is : ", Result)

if __name__ == "__main__":
    main()