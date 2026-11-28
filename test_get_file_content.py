from functions.get_file_content import get_file_content


print("Test 1:")
print(get_file_content("./calculator", "main.py"))

print("Test 2:")
print(get_file_content("./calculator", "nonexistent.py"))

print("Test 3:")
print(get_file_content("./calculator", "../main.py"))

print("Test 4:")
print(get_file_content("./calculator", "/etc/passwd"))

print("Test 5:")
print(get_file_content("./calculator", "."))