# take input gender and decide the sentenses 
# gender = input("please tell me your gender in (m, f):")
# if gender == "m":
#     print("hello sir how are you ?")
# else:
#     print("hello maam how are you ?")     





gender = input("please tell me your gender in (m,M,F,f):")
if gender == "m" or gender == "M":
    print("hello sir how are you ?")
elif gender == "f" or gender == "F":
    print("hello mam how are you ?")
else:
    print("sorry you are not male or female")   