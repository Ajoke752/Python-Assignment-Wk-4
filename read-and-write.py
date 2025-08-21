
 # Read the contents of input.txt
with open("input.txt", "r") as file:
    content = file.readlines()

    # Write the contents to output.txt
    with open("output.txt", "w") as output_file:
        output_file.writelines(content)




# Prompt the user to enter a file name to read
user_input = input("Enter the file name you want to read: ")

try:
    # Try to open and read the user-specified file
    with open(user_input, "r") as file:
        content = file.readlines()

except FileNotFoundError:
    # Handle the case where the file does not exist
    print(f"File '{user_input}' not found.")