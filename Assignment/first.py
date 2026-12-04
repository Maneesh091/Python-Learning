# write the python program to print the content if a directry Here is a simple Python program that prints the contents of a directory:
import os 
# specify the directry path you want to print the contents of
directory_path = '/'  # replace with your directory path
contents = os.listdir(directory_path)
for item in contents:
    # prints the contents of the directory
  print(item) 