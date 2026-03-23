ta = float(input("Input the Bill Amount (in dollars) : "))
ag = float(input("Input the Amount Given( in dollars) : "))

if ta > ag :
    print("Amount due to give  is $",ta - ag)
else :
    print("Amount due to be returned is $",ag - ta)    

