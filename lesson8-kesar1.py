def kesar1(message,k):
    message=message.lower()
    abc="abcdefghijklmnopqrstuvwxyz"
    new_message=""
    for ch in message:
        if ch in abc:
            p=abc.index(ch)
            c=(p+26-k)%26
            new_message += abc[c]
        else:
            new_message += ch

    return new_message

encoded_message=input("Enter an encoded message - ")
my_message=kesar1(encoded_message,3)
print (encoded_message)
print (my_message)

