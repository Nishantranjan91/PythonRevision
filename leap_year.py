year = int(input("please enter a year:- "))
if year % 100 == 0 and year % 400 == 0:
    print(f"your entered year {year} is a leap year")
elif year % 100 != 0 and year % 4 == 0:
    print(f"your entered year {year} is a leap year")
else:
    print(f"your entered year {year} is not a leap year")