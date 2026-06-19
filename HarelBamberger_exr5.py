#The coding function.
def mitpatel(message):
   helper = []
   row1 = []
   row2 = []
   row3 = []
   row4 = []
   spaces = []
   row = 1

   #create the 4 rows.
   for x in range(len(message)):
      if message[x].isspace():
         spaces.append(x) #save the locations of the spaces.
      else:
         match row:
            case 1:
               row1.append(message[x])
            case 2:
               row2.append(message[x])
            case 3:
               row3.append(message[x])
            case 4:
               row4.append(message[x])

         row += 1
         if (row == 5):
            row = 1
   row1 = "".join(str(i) for i in row1)
   row2 = "".join(str(i) for i in row2)
   row3 = "".join(str(i) for i in row3)
   row4 = "".join(str(i) for i in row4)

   #create the helper array.
   helper.append(row1)
   helper.append(row2)
   helper.append(row3)
   helper.append(row4)
   helper = "".join(str(i) for i in helper)
   
   #now let's add spaces.
   for x in spaces:
     helper  = helper[:x] + " " + helper[x:]       

   return helper

#Main function.
f = open('HarelBamberger_input.txt', 'r')
h = open('HarelBamberger_output.txt', 'w')
message = f.readline()
while(message != ''): #Didn't finish to read the file.
    h.write(mitpatel(message))
    message = f.readline()

f.close()
h.close()





    
    

    
    
