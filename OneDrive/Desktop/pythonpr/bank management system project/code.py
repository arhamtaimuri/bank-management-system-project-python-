accounts={
    "ali": 2000,
    "sami": 50,
    "dan": 5000,
    "nate": 9000,
    "bryan": 15000
}

def newacc():
    name=str(input(" enter account name:   "))
    amount=int(input("enter amount:    "))
    accounts.update({name:amount})
    print("account created successfully")
    print(accounts)

def deposit():
    name=str(input(" enter account name:   "))
    newamount=int(input("enter amount:   "))
    if(name in accounts): 
        accounts[name] += newamount
        print(" amount deposited successfully! ")
        print(accounts)
    else: print("account not found!")

def withdrawal():
    name=str(input(" enter account name:   "))
    newamount=int(input("enter amount:   "))
    if(name in accounts): 
        accounts[name] -= newamount
        print(" amount withdrawed successfully! ")
        print(accounts)
    else: print("account not found!")


print("enter choice: \n")
print("1. deposit")
print("2. withdraw")
print("3. newaccont")
print("4. exit")

choice=1
while(choice<=1):
    
    choice = int(input("enter choice:  "))
    if(choice==1): deposit()
    elif(choice==2): withdrawal()
    elif(choice==3): newacc()
    elif(choice==4): print("exiting")
    else: print("Something went wrong!")
    
    
