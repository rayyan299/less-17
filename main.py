# Step 1: Create a file and write some data to it
with open("sample.txt", "w") as file:
    file.write("Hello!\n")
    file.write("This is a sample file.\n")
    file.write("We are learning file handling in Python.\n")

print("✅ File created and written successfully.")

# Step 2: Read and display the content of the file
print("\n📖 Reading the file content:")
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())

# Step 3: Add new content (append)
with open("sample.txt", "a") as file:
    file.write("Let's add one more line at the end.\n")

print("\n➕ New line appended.")

# Step 4: Read again to see the changes
print("\n🔁 File after appending new line:")
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

# Step 5: Count number of lines in the file
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print(f"📏 Total lines in the file: {len(lines)}")
