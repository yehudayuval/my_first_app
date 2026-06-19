def sofiut(message):
    new_message1=""
    for tav in message:
        if tav == 'ך':
            new_message1 += 'כ'
        elif tav == 'ם':
            new_message1 += 'מ'
        elif tav == 'ן':
            new_message1 += 'נ'
        elif tav == 'ף':
            new_message1 += 'פ'
        elif tav == 'ץ':
            new_message1 += 'צ'
        else:    
            new_message1 += tav
    return new_message1

def sofiut2(message):
    new_message2=""
    for i in range(len(message)-1):
        tav=message[i]
        if tav == 'כ' and message[i+1]==' ':
            new_message2 += 'ך'
        elif tav == 'מ' and message[i+1]==' ':
            new_message2 += 'ם'
        elif tav == 'נ' and message[i+1]==' ':
            new_message2 += 'ן'
        elif tav == 'פ' and message[i+1]==' ':
            new_message2 += 'ף'
        elif tav == 'צ' and message[i+1]==' ':
            new_message2 += 'ץ'
        else:    
            new_message2 += tav
    
    tav=message[-1]
    if tav == 'כ':
        p=message.index(tav)
        new_message2 += 'ך'
    elif tav == 'מ':
        p=message.index(tav)
        new_message2 += 'ם'
    elif tav == 'נ':
        p=message.index(tav)
        new_message2 += 'ן'
    elif tav == 'פ':
        p=message.index(tav)
        new_message2 += 'ף'
    elif tav == 'צ':
        p=message.index(tav)
        new_message2 += 'ץ'
    else:    
        new_message2 += tav
    return new_message2

def atbash(message):
    message=message.lower()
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

my_message=input ("Enter your hebrew message - ")
my_message1=sofiut(my_message)
encoded_message=atbash(my_message1)

print (my_message1)
print (encoded_message)

my_message2=sofiut2(atbash(encoded_message))
print (my_message2)
