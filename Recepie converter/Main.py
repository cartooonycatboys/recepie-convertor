def ctg(cups,grams):
    return cups*grams

def ttt(tablesp):
    return tablesp*3

def gtc(grams,cups):
    return grams/cups

while True:

    print("Welcome To The recepie converter app\n 1. Convert Cups To Grams \n 2. Convert Table Spoon To Tea Spoon\n 3. Convert Grams To Cups \n 4.Exit")
    choice=int(input("What Option Do You Choose?"))

    if choice==1:
        cups=int(input("Tell The Amount Of Cups"))
        amntgrams=int(input("How much grams do you want"))
        reserve=ctg(cups,amntgrams)
        print(reserve)

    if choice==2:
        tablespoon=int(input("How much tblspns do you want"))
        reserve=ttt(tablespoon)
        print(reserve)

    if choice==3:
        grams=int(input("How much grams do you want?"))
        cups2=int(input("How much cups do you want?"))
        reserve=gtc(grams,cups2)
        print(reserve)

    if choice==4:
        print("goodbye")
        break