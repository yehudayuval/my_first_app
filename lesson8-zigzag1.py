def zigzag1(message):
    length=len(message)
    new_message=""
    if length%2==0:
        line1=message[0:int(length/2)]
        line2=message[int(length/2):]
        print (line1)
        print (line2)
        for i in range(int(length/2)):
            new_message += line1[i] + line2[i]   
    else:
        line1=message[0:int(length/2+1)]
        line2=message[int(length/2+1):]
        print (line1)
        print (line2)
        for i in range(int(length/2)):
            new_message += line1[i] + line2[i]
        new_message += line1[i+1]
    
    return new_message

#encoded_message="cmueoptr"
encoded_message=input("Enter encoded masege - ")
my_message=zigzag1(encoded_message)
print (encoded_message)
print (my_message)
