#The decoding function.
def demitpatel(message):
   helper = message.replace(' ','')

   #Recreate the rows.
   #Find the starting point of each row.
   start2 = 0
   start3 = 0
   start4 = 0
   if(len(helper) % 4 > 0):
      start2 += 1
      start3 += 1
      start4 += 1
   if(len(helper) % 4 > 1):
      start3 += 1
      start4 += 1
   if(len(helper) % 4 > 2):
      start4 += 1
   start2 += len(helper) // 4
   start3 += 2 * len(helper) // 4
   start4 += 3 * len(helper) // 4

   #Create the rows.
   row1 = ""
   row2 = ""
   row3 = ""
   row4 = ""
   for x in range(start2):
       row1 += helper[x]
   for x in range(start2, start3):
       row2 += helper[x]
   for x in range(start3, start4):
       row3 += helper[x]
   for x in range(start4, len(helper)):
       row4 += helper[x]

   #Use the rows to create the message.
   new_message = ""
   for x in range(len(helper) // 4):
       new_message += row1[x]
       new_message += row2[x]
       new_message += row3[x]
       new_message += row4[x]
   if(len(helper) % 4 > 0):
       new_message += row1[len(helper) // 4]
   if(len(helper) % 4 > 1):
       new_message += row2[len(helper) // 4]
   if(len(helper) % 4 > 2):
       new_message += row3[len(helper) // 4]

   #Add spaces to the message.
   for x in range(len(message)):
      if message[x].isspace():
         new_message = new_message[:x] + " " + new_message[x:]
   return new_message


#Main function.
f = open('HarelBamberger_output.txt', 'r')
h = open('HarelBamberger_output2.txt', 'w')
message = f.readline()
while(message != ''): #Didn't finish to read the file.
    print(demitpatel(message))
    h.write(demitpatel(message))
    message = f.readline()

f.close()
h.close()


