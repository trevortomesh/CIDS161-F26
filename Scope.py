globVar = 1

def increase():
    global globVar
    globVar = globVar + 1
    print(globVar)

def sayHello():
    global globVar
    globVar = 1000
    print("Hello!")

def myFunc():
    print(globVar)

def main():
    #increase()
    sayHello()
    print(globVar)
    # locVar = 2
    # print(locVar)
    # myFunc()
    # print(globVar)

main()