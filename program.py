"""
File Read & Write Challenge with Error Handling
This program reads a file, modifies its content, and writes to a new file
while implementing proper error handling.
"""

def read_and_modify_file():
    """
    Asks the user for a filename, reads its content, modifies it,
    and writes the modified content to a new file.
    """
    # Ask user for input filename
    input_filename = input("Enter the name of the file to read: ")
    
    try:
        # Attempt to open and read the file
        with open(input_filename, 'r') as input_file:
            content = input_file.read()
            print(f"Successfully read {input_filename}")
            
            # Modify the content (in this example, converting to uppercase)
            modified_content = content.upper()
            
            # Ask user for output filename
            output_filename = input("Enter the name for the output file: ")
            
            try:
                # Attempt to write to the output file
                with open(output_filename, 'w') as output_file:
                    output_file.write(modified_content)
                    print(f"Successfully wrote modified content to {output_filename}")
                    
            except IOError as e:
                print(f"Error writing to file {output_filename}: {e}")
                
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{input_filename}'.")
    except IOError as e:
        print(f"Error reading file {input_filename}: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("File Read & Write Challenge with Error Handling")
    print("-" * 50)
    
    # Run the main function
    read_and_modify_file()
    
    print("\nThanks for using the program!")
