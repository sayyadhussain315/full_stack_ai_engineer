##print("hello world");
## Menu Driven Calculator

def add(a,b):
    return (a+b);

def subtract(a,b):
    return (a-b);

def multiply(a,b):
    return (a*b);

def divide(a,b):
    return (a/b);


while True:
    print("\nMenu")
    print("0 Exit")
    print("1 Addition")
    print("2 Subtraction")
    print("3 Multiplication")
    print("4 Division")
    
    choice = input("Enter your choice: ");
    
    if choice == "0":
        print("Exiting program........");
        break;
    
    num1 = float(input("Enter your first number: "));
    num2 = float(input("Enter your second number: "));
        
    if choice == '1':
        print("Result ", add(num1,num2));
    elif choice == '2':
        print("Result", subtract(num1,num2));
    elif choice == '3':
            print("Result", multiply(num1,num2));
    elif choice == '4':
            print("Result", divide(num1,num2));
    else:
        print("\nInvalid input.....");
                  
                  
                
            
            
        
 