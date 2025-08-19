
try:
    with open("input.txt", "r") as file:
        data = file.read()
        print("File read successfully.")

#Change the content of the file to UPPERCASE 
modified_content = file.read().upper()

# Write the modified content to a new file
with open("output.txt", "w") as output_file:
    output_file.write(modified_content)
    print(modified_content)



except FileNotFoundError:
    print("Error: The file 'input.txt' does not exist.")

