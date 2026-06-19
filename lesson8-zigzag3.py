def zigzag3(message):
    line1=message[::4]
    line2=message[1::2]
    line3=message[2::4]
    print (line1)
    print (line2)
    print (line3)
    mew_message=line1+line2+line3
    return mew_message

my_message=input ("Enter your message - ")
encoded_massege=zigzag3(my_message)
print (my_message)
print (encoded_massege)
