code={"india":"0091", "austrailia":'0025','nepal':'00977'}
country=input("Enter country : ").lower()
for i in code:
    if i==country:
        print("Country code is :", code[i])
        break
    else:
        print("Error, country not found")
        break
