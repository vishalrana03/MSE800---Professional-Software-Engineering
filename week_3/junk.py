# --- STEP 1: Count total lines in original file ---
with open("junk.txt", "r") as file:
    lines = file.readlines()
    total_lines = len(lines)

print(f"Total number of lines before appending: {total_lines}")

# --- STEP 2: Add a new line at the end of junk.txt ---
new_line = "text file nanalyssis\n"

with open("junk.txt", "a") as file:
    file.write(new_line)

print("Added new line to junk.txt successfully.")

# --- STEP 3 & 4: Convert all text to lowercase and save updated file ---
with open("junk.txt", "r") as file:
    content = file.read()

# Convert entire file content to lowercase
lowercase_content = content.lower()

# Save processed lowercase content back into junk.txt
with open("junk.txt", "w") as file:
    file.write(lowercase_content)

print("File processed and updated to lowercase successfully!")