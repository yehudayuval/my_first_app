from docx import Document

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

input_file=input ("Enter name of file (press Enter for \"test.docx\") - ")

if input_file=="":
    input_file="test.docx"
    
# קריאה מקובץ קיים
source_doc = Document(input_file)

# יצירת קובץ חדש
new_doc = Document()

# העתקת הטקסט פסקה-פסקה
for para in source_doc.paragraphs:
    new_doc.add_paragraph(atbash(para.text))

# שמירת המסמך החדש
new_doc.save("embeded_output.docx")


print ("embeded file is generated")
