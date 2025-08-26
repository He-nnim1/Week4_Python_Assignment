def file_read_write():
    filename = input("Enter the name of the file to read: ")

    try:
        # opening the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content
        modified_content = content.upper()

        # Write modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File has been read successfully and modified content written to '{new_filename}'")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    



file_read_write()
