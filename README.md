
### File Read & Write Challenge 

# What the Program Does
1. The program asks the user to enter the name of a file to read.
2. It opens the file and reads its content.
3. The content is modified by converting all text to uppercase.
4. The modified content is saved into a new file.

   * The new file is named by adding the prefix **“modified\_”** to the original filename.
5. If something goes wrong (e.g., the file does not exist), the program displays an error message.


# Example Scenario
* Suppose the file `notes.txt` contains the text:
  *Hello Amri, I like your shirt.*
* After running the program, a new file called `modified_notes.txt` will be created.
* The new file will contain:
  *HELLO AMRI, I LIKE YOUR SHIRT.*


# Error Handling
The program handles different types of errors:
* **File not found**: When the user enters a filename that does not exist.
* **Permission error**: When the user does not have permission to open or write to a file.

# How to Use
1. Save the program in a Python file (for example: `file_read_write.py`).
2. Make sure you have Python 3 installed on your computer.
3. Run the program.
4. Enter the name of the file you want to read when prompted.
5. Check the new file (with the prefix **“modified\_”**) to see the uppercase version of the content.
