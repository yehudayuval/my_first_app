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
    print (line1)
    print (line2)
    print (line3)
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

#encoded_message="cusoptrme"
encoded_message="maieadls ueynm syhd n  ie njrslm e uaiviea"
#encoded_message="Maieadl jsmynm sYhd n  iei euae e uaIvnrl"
#encoded_message="Maieadls eaynm sYhd n  ie nNv akv e uaivieYo"
#encoded_message="Yabmo r i auegn"
#encoded_message="Yaagno r  i auebM"
my_message=zigzag31(encoded_message)
print (encoded_message)
print (my_message)
