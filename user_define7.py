def Addition(No1, No2):
   Result =0
   Result = No1 + No2 
   return Result
def substraction(No1, No2):
   Result =0
   Result = No1 + No2 
   return Result
def main():
    value1 = int(input("Enter 1st number: "))
    value2 = int(input("Enter 2nd number: "))

    ans = Addition(value1,value2)
    print("Addition is : ",ans)

    ans = substraction(value1,value2)
    print("Addition is : ",ans)     

if __name__ == "__main__":
    main()