def process_file():
    # Ask user for input filename
    input_filename = input("Enter the input filename (e.g., input.txt): ")

    # Generate output filename by appending '_modified' before the extension
    output_filename = input_filename.rsplit('.', 1)[0] + '_modified.' + input_filename.rsplit('.', 1)[1] if '.' in input_filename else input_filename + '_modified'

    try:
        # Open and read the input file
        with open(input_filename, 'r') as input_file:
            content = input_file.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)

        print(f"Success! Modified content written to {output_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist. Please check the filename and try again.")
    except PermissionError:
        print(f"Error: Permission denied when accessing '{input_filename}' or creating '{output_filename}'. Check your permissions.")
    except IsADirectoryError:
        print(f"Error: '{input_filename}' is a directory, not a file.")
    except UnicodeDecodeError:
        print(f"Error: '{input_filename}' is not a valid text file or has an unsupported encoding.")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    process_file()