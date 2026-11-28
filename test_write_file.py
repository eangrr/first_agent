
from functions.write_file import write_file



print(write_file("./calculator", "test.txt", "Hello World"))
print(write_file("./calculator", "test_folder/test.txt", "Hello"))
print(write_file("./calculator", "/tmp/fix.py", "Hello"))
print(write_file("./calculator", "../test.txt", "Hello"))
print(write_file("./calculator", ".", "Hello"))