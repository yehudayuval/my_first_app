def line(massege):
    line_massege = massege[::-1]
    return line_massege

my_massege=input("Enter your message - ")
print (my_massege)

encoded_massege=line(my_massege)
print (encoded_massege)

my_massege=line(encoded_massege)
print (my_massege)
