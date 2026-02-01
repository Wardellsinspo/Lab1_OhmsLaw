##Calculating current with a basic zero check.
voltage = float(input("Enter voltage (v): "))
resistance = float(input("Enter resistance (ohms): "))
if resistance != 0:
    current = voltage / resistance
    print("Current (A):", current)
else:
    print("Error: Resistance (ohms) cannot be zero")


##Using iteration to allow multiple calculations.
while True :
    voltage = float(input("Enter voltage (v): "))
    resistance = float(input("Enter resistance (ohms): "))
    if resistance != 0:
        print("Current (A):", voltage / resistance)
    else:
        print("Error: Resistance (ohms) cannot be zero")


##Exception handling for Invalid inputs.
    try :
        voltage = float(input("Enter voltage (v): "))
        resistance = float(input("Enter resistance (ohms): "))
        current = voltage / resistance
        print("Current (A):", current)
    except ValueError :
        print("Error: Please enter a number.")
    except ZeroDivisionError :
        print("Error: cannot divide by zero.")

##Power calculations.
    v = float(input("Enter voltage (v): "))
    r = float(input("Enter resistance (ohms): "))
    i = v/r
    p = v*i
    print("Current (A):", i)
    print ("Power :", p)

