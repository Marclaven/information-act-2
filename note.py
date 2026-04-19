def main():
    filename = "notes.txt"

    try:
       
        user_message = input("Enter a short note/message: ")
        with open(filename, "w") as file:
            file.write(user_message + "\n")
        print(f"\n--- Message saved to {filename} ---\n")

     
        print("Reading current file content:")
        with open(filename, "r") as file:
            content = file.read()
            print(content)

       
        new_note = input("Enter another note to add: ")
        with open(filename, "a") as file:
            file.write(new_note + "\n")
        
       
        print("\n--- Updated File Content ---")
        with open(filename, "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("Error: The system could not find the specified file.")
    except PermissionError:
        print("Error: You do not have the required permissions to access this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()  