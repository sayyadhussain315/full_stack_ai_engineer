num = int(input("Please enter a number: "));

if num > 1: 
    for i in range(2,num):
        if num % i == 0:
            print(f"{num} is not a prime number.");
            print("inner loop");
            break;
    else:
        print(f"{num} is a prime number.");    
else:
    print(f"{num} is not a prime number.");    