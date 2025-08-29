def studentinfo():
    print("Hi")
studentinfo()

def student():
    '''use of j fuhefuhjfgoiktt'''
print(student.__doc__)

def tip(bill,tip_per):
    total=bill*(1+0.01*tip_per)
    total=round(total,2)
    print(f"please pay {total}")
tip(177,28)
def cube(number):
    return number*number*number
def by_3(number):
    if number %3 ==0:
        return cube(number)
    else:
        return False
print(by_3(9))
print(by_3(7))

n=input("Enter a number as you wish: ")
def fact(x):
    if x == 1 or x == 0:
        return 1
    else:
        return x*fact(x-1)
print(fact(n))
users=[]
pins=[]
balances=[]
def open_account(u,p,b):
    if u in users:
        print("Account exists")
    else:
        users.append(u)
        pins.append(p)
        balances.append(b)
def check_balance(u,p):
    if u in users:
        i=users.index(u)
        print(f"Your balance is {balances[i]}")
open_account("Zabir" , "123456789" , 5000)
check_balance("Zabir","123456789")
