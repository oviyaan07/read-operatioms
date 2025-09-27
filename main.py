f=open("sample.txt","w")
f.write("hello world")
f.write("\nwelcome to python")
f.close()

f=open("sample.txt","r")
data=f.read()
print(data)
f.close()

f=open("sample.txt","a")
f.write("\nthis is a new line")
f.close()