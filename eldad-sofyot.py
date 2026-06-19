def atbash(msg):
    newmsg = ""
    abc = "אבגדהוזחטיכלמנסעפצקרשת"
    for c in msg:
        if c in abc:
            i = getAtbashIndex(c)
            newmsg = newmsg + i
        elif c == "ם":
            i = "מ"
            i = getAtbashIndex(i)
            newmsg = newmsg + i
        elif c == "ן":
            i = "נ"
            i = getAtbashIndex(i)
            newmsg = newmsg + i
        elif c == "ץ":
            i = "צ"
            i = getAtbashIndex(i)
            newmsg = newmsg + i
        elif c == "ף":
            i = "פ"
            i = getAtbashIndex(i)
            newmsg = newmsg + i
        elif c == "ך":
            i = "כ"
            i = getAtbashIndex(i)
            newmsg = newmsg + i
        else:
            newmsg = newmsg + c

    return newmsg

def getAtbashIndex(c):
    abc = "אבגדהוזחטיכלמנסעפצקרשת"
    if c in abc:
        return abc[len(abc) - abc.index(c) - 1]

my_message = input("Enter your message - ")
encoded_message = atbash(my_message)
print(my_message)
print(encoded_message)

my_message = atbash(encoded_message)
print(my_message)
