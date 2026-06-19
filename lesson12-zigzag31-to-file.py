def zigzag31(message):
    length=len(message)
    #print(length)
    if length%4==0:
        n1=int(length/4)
        n2=int(length/2)
        n3=int(length-n1-n2)
    else:
        n1=int(length/4+1)
        n2=int(length/2)
        n3=int(length-n1-n2)
    #print(n1)
    #print(n2)
    #print(n3)
    new_message=""

    line1=message[0:n1]
    line2=message[n1:n2+n1]
    line3=message[n2+n1:]
##    print (line1)
##    print (line2)
##    print (line3)
    for i in range(int(length/3)):
        if i<len(line1):
            new_message += line1[i]
            #print(new_message)
        if i*2<len(line2):
            new_message += line2[i*2]
            #print(new_message)
        if i<len(line3):
            new_message += line3[i]
            #print(new_message)
        if i*2+1<len(line2):
            new_message += line2[i*2+1]
            #print(new_message)
    return new_message
    



#main program
h = open ('output-zigzag31.txt','w',encoding="utf-8")
    
f = open ('output-zigzag3.txt','r',encoding="utf-8")
line = f.readline()
while (line!=""):
    x=len(line)
    line=line[:x-1]
    encoded_line=zigzag31(line)
    print(encoded_line)
    h.write(encoded_line+'\n')
    line = f.readline()

f.close()
h.close()
