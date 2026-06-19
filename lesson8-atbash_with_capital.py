def atbash(message):
    #message=message.lower()
    abc="abcdefghijklmnopqrstuvwxyz"
    ABC=abc.upper()
    new_message=""
    for ch in message:
        if ch in abc:
            p=abc.index(ch)
            c=26-p-1
            new_message += abc[c]
        elif ch in ABC:
            p=ABC.index(ch)
            c=26-p-1
            new_message += ABC[c]
        else:
            new_message += ch

    return new_message

#main
my_message=input ("Enter your message - ")
encoded_message=atbash(my_message)
print (my_message)
print (encoded_message)

my_message=atbash(encoded_message)
print (my_message)
