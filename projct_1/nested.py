attendance = int(input("Attendance: "))
grade = float(input("Grade: "))

if attendance >= 90:
    if grade >= 3.75:
        print("Got 100% Scholarship")
    elif grade >= 3.0:
        print("Got 50% Scholarship")
    else:
        print("you losser")
elif attendance >= 70 :
        if grade >= 3.5 :
            print("Got 50% Scholarship")
        elif grade >= 3.0 :
            print("Got 20% Scholarship")
        else:
            print("you Looser....")
else  :
    print("AYou Losser..")