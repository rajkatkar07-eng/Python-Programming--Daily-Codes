from functools import reduce

def check_even(no):
    return (no % 2 ==0)
def increment(no):
    return no + 1
def addition(no1,no2):
    return no1 + no2
def main():
    data = [1,2,3,4,5,6]
    print("Input data :",data)
    FData = list(filter(check_even, data))
    print("data after filter : ",FData)
    MData = list(map(increment, FData))
    print("Data after map : ",MData)
    RData = reduce(addition, MData)
    print("Data after reduce :",RData)
if __name__=="__main__":
    main()