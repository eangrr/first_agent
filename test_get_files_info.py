from functions.get_files_info import get_files_info


print("Test 1:")
print(get_files_info("./calculator", "."))

print("Test 2:")
print(get_files_info("./calculator", "/bin"))

print("Test 3:")
print(get_files_info("./calculator", "../"))

print("Test 4:")
print(get_files_info("./calculator", "main.py"))

print("Test 5:")
print(get_files_info("./calculator", "/"))

print("Test 6:")
print(get_files_info("./calculator", "nonexistent"))


