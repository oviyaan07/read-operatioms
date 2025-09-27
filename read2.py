f=open("newfile.txt","x")
f.close()

import os

print("checking if the file exists")
if os.path.exists("newfile.txt"):
    print("file exists")
else:
    print("file does not exist")

os.remove("newfile.txt")