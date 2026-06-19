def zigzag(message):
    even=message[::2]
    odd=message[1::2]
    print (even)
    print (odd)
    mew_message=even+odd
    return mew_message

my_message=input ("Enter your message - ")
encoded_massege=zigzag(my_message)
print (my_message)
print (encoded_massege)
