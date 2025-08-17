def modify_and_write_file(input_filename, output_filename):
    try:
        # Read the content from the input file
        with open(input_filename, 'r') as file:
            content = file.read()
        
        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()
        
        # Write the modified content to the output file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        
        print(f"File successfully modified and written to {output_filename}")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_filename}' or write to '{output_filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Ask the user for the filename
input_filename = input("Enter the filename to read: ")
output_filename = "modified_" + input_filename

# Call the function
modify_and_write_file(input_filename, output_filename)
