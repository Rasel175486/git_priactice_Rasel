from datetime import datetime
from utils import get_greeting, add, subtract, multiply

def main():
    
    name = "Rasel"
    print(f"Name: {name}")
  
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"Today's Date: {today}")
    

    print(get_greeting(name))

    # Perform basic calculations
    num1, num2 = 10, 5
    print(f"Addition: {num1} + {num2} = {add(num1, num2)}")
    print(f"Subtraction: {num1} - {num2} = {subtract(num1, num2)}")
    print(f"Multiplication: {num1} * {num2} = {multiply(num1, num2)}")

if __name__ == "__main__":
    main()
