def zigzag3(message):
    line1=message[::4]
    line2=message[1::2]
    line3=message[2::4]
##    print (line1)
##    print (line2)
##    print (line3)
    mew_message=line1+line2+line3
    return mew_message



#main program
   
f = open ('test-input.txt','r',encoding="utf-8")
h = open ('output-zigzag3.txt','w',encoding="utf-8")
line = f.readline()
while (line!=""):
    x=len(line)
    line=line[:x-1]
    encoded_line=zigzag3(line)
    print(encoded_line)
    h.write(encoded_line+'\n')
    line = f.readline()

f.close()
h.close()
