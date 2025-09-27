opfile=open("updatedfile.txt","w")
ipf=open("Repeated.txt","r")
linsceen=set()
for i in ipf:
    if i not in linsceen:
        opfile.write(i)
        linsceen.add(i)
opfile.close()
ipf.close()