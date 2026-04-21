import string
import secrets

def generate_password(length: int) -> str:
    """Generates a secure password using letters, digits, and symbols."""
    # Define our character pool
    pool = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the password
    return "".join(secrets.choice(pool) for _ in range(length))

def main():
    print("=== Secure Password Generator ===")
    
    # Outer loop to keep the program running
    while True:
        try:
            # Get user input for length
            user_input = input("\nEnter desired password length: ")
            length = int(user_input)
            
            if length < 1:
                print("Please enter a length greater than 0.")
                continue
            
            # Generate and print the password
            password = generate_password(length)
            print(f"Generated Password: {password}")
            
            # --- THE NEW PART: Ask user if they want to go again ---
            repeat = input("\nWould you like to generate another password? (yes/no): ").lower().strip()
            
            if repeat not in ['yes', 'y']:
                print("Thanks for using the generator. Goodbye!")
                break # This breaks the 'while True' loop and ends the program
                
        except ValueError:
            print("Invalid input! Please enter a number for the length.")

if __name__ == "__main__":
    main()