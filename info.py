def main():
    try:
       
        username = input("Enter Username: ")
      
        age = int(input("Enter Age: "))

       
        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")
        
        print("\nData saved successfully!")

        print("\n--- Saved Users ---")
        with open("users.txt", "r") as file:
            content = file.read()
            print(content)

    except ValueError:
    
        print("Error: Please enter a valid numerical value for Age.")
    
    except Exception as e:
        
        print(f"An unexpected error occurred: {e}")

    finally:
        
        print("System complete.")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()