def kesar(message,k):
    message=message.lower()
    abc="abcdefghijklmnopqrstuvwxyz"
    new_message=""
    for ch in message:
        if ch in abc:
            p=abc.index(ch)
            c=(p+k)%26
            new_message += abc[c]
        else:
            new_message += ch

    return new_message

my_message=input("Enter your message - ")
encoded_message=kesar(my_message,3)
print ()
print (my_message)
print (encoded_message)
