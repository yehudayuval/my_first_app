def sofiut(message):
    new_message=""
    for tav in message:
        if tav == 'ך':
            new_message += 'כ'
        elif tav == 'ם':
            new_message += 'מ'
        elif tav == 'ן':
            new_message += 'נ'
        elif tav == 'ף':
            new_message += 'פ'
        elif tav == 'ץ':
            new_message += 'צ'
        else:    
            new_message += tav
    return new_message

def atbash(message):
    abc="אבגדהוזחטיכלמנסעפצקרשת"
    new_message=""
    for ch in message:
        if ch in abc:
            p=abc.index(ch)
            c=22-p-1
            new_message += abc[c]
        else:
            new_message += ch

    return new_message

#main
my_message=input ("Enter your hebrew message - ")
my_message1=sofiut(my_message)

encoded_message=atbash(my_message1)
print (my_message1)
print (encoded_message)

my_message2=atbash(encoded_message)
print (my_message2)
