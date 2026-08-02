from datetime import datetime
from utils import get_greeting

def main():
    # Print name
    name = "Rasel"
    print(f"Name: {name}")
    
    # Print today's date
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"Today's Date: {today}")
    
    # Print a greeting message using the utility module
    print(get_greeting(name))

if __name__ == "__main__":
    main()
