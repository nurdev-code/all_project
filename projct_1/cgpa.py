subject_name = input("subject name: ")
mark = int(input("enter mark: "))

grad = " "
gpa = 0.0
valid = True

if mark > 100:
    print ("Invalid Import")
    valid = False
elif mark >= 80 and mark <= 100:
    grad = "A+"
    gpa = 5.0
elif mark >= 70 and mark <= 79 :
    grad = "A"
    gpa = 4.0
elif mark >=60 and mark <= 69 :
    grad = "A-"
    gpa = 3.5
elif mark >=50 and mark <= 59 :
    grad = "B"
    gpa = 3.0
elif mark >=40 and mark <=49 :
    grad = "C"
    gpa = 2.0
elif mark >=33 and mark <=39 :
    grad = "D"
    gpa = 1.0
elif mark >=0 and mark <=32 :
    grad = "F"
    gpa = 0.0

else:
    print("Invalid Import")
    valid = False

if valid == True :
    print(f"Subject: {subject_name}")
    print(f"Grade: {grad}")
    print(f"GPA: {gpa}")