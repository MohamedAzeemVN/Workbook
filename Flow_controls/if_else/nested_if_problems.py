# WAP to calculate electricity bill. Accept the number of units from the user.
#       unit                price
#    first 100 unit-----no price
#    next 100 unit------Rs 5/unit
#    after 200 unit-----Rs 10/unit

unit=int(input("enter unit: "))
if unit<=100:
    print("free charge")
else:
    if unit>100 and unit<=200:
        bill=(unit-100)*5
        print("ur current bill is Rs",bill)
    else:
        bill=500+(unit-200)*10
        print("ur current bill is Rs", bill)