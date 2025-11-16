first=float(input("enter first number"))
second=float(input("enter second number"))
symbol=input("enter symbol")
def add(first,second):
    return first+second
def sub(first,second):
    return first-second
def mul(first,second):
    return first*second
def div(first,second):
    return first/second
if symbol in ('+','-','*','/'):
    if symbol == '+':
        print(first+second)
    elif symbol == '-':
        print(first-second)
    elif symbol == '*':
        print(first*second)
    else:
        print(first/second)