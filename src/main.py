from datetime import datetime
from utils import get_greeting

def main():
    
    name = "Rasel"
    print(f"Name: {name}")
  
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"Today's Date: {today}")
    

    print(get_greeting(name))

if __name__ == "__main__":
    main()
