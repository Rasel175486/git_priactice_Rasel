from datetime import datetime
from utils import get_greeting, add, subtract, multiply, divide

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

    # Perform division with error handling
    try:
        print(f"Division: {num1} / {num2} = {divide(num1, num2)}")
        print(f"Division: {num1} / 0 = {divide(num1, 0)}")
    except ValueError as e:
        print(f"Error during division: {e}")

if __name__ == "__main__":
    main()
