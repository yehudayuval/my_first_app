#The coding function.
def albam(message):
    message = message.lower() #So we don't get bugs because of capital letters.
    helper = "abcdefghijklmnopqrstuvwxyz" #Our helping string.
    new_message = ""
    for x in message:
        if x.isalpha(): #Letter
            new_message += helper[(helper.index(x) + 13) % 26] #Our formula.
        else: #Not a letter
            new_message += x 
    return new_message

#main function.
f = open('HarelBamberger_output.txt', 'r')
h = open('HarelBamberger_output2.txt', 'w')
message = f.readline()
while(message != ''): #Didn't finish to read the file.
    h.write(albam(message) + '\n')
    message = f.readline()

f.close()
h.close()


