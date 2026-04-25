def main():
    try:
        
        username = input("Enter Username: ")
        age_input = input("Enter Age: ")

      
        age = int(age_input)

       
        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")
        
        print("\nData saved successfully!")

        
        print("\n--- Current Saved Users ---")
        with open("users.txt", "r") as file:
            content = file.read()
            print(content)

    except ValueError:
       
        print("Error: Invalid input. Please enter a numerical value for age.")
    
    except FileNotFoundError:
        
        print("Error: users.txt not found.")

    finally:
       
        print("\nSystem complete.")

if __name__ == "__main__":
    main()