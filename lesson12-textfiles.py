h = open ('c:/python-files/output-file.txt','w')
f = open ('c:/python-files/test-file.txt','r')

line = f.readline()
while (line!=""):
    x=len(line)
    line = line[:x-1]
    print(x)
    print(line)
    h.write(line+'\n')
    line = f.readline()

f.close()
h.close()
