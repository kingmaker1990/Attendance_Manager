import json
with open("attendance.json", "r") as file:
    subjects = json.load(file)
def save_data():
    with open("attendance.json", "w") as file:
        json.dump(subjects, file, indent=4)
print("WELCOME TO ATTENDANCE TRACKER")
print("1.ADD SUBJECT")
print("2.MARK ATTENDANCE")
print("3.SHOW ATTENDANCE")
print("4.ATTENDANCE HISTORY")
print("5.DELETE SUBJECT")
print("6.CALCULATE ATTENDANCE PERCENTAGE")
print("7.EXIT")
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        subject = input("Enter your subject: ")
        subjects[subject] = []
        save_data()
        print(f"{subjects} is added as a subject  succesfully")
    elif choice == 2:
        date=input("ENTER DATE: ")
        print(subjects)
        n= input("Choose subject ")
        if n in subjects:
            x = input("PRESENT (P) OR ABSENT (A): ")
            attendance = {"date": date, "status": x}
            subjects[n].append(attendance)
            save_data()
            if x == "P":
                print("Attendance marked as present")
            elif x == "A":
                print("Attendance marked as absent ")
            else:
                print("PLEASE ENTER ONLY P OR A")

        else:
            print("subject not found ")

    elif choice == 3:
        print(f"HERE IS YOUR ATTENDANCE {subjects}")
    elif choice == 4:
        n = input("ENTER THE SUBJECT WHOSE HISTORY YOU WANT TO SEE: ")

        if n in subjects:
            print(f"Your attendance history for {n} is:")

            for record in subjects[n]:
                print(record)

        else:
            print("SUBJECT NOT FOUND")
    elif choice == 5:
        remove = input("ENTER THE SUBJECT TO REMOVE: ")
        if remove in subjects:
            subjects.pop(remove)
            save_data()
            print(f" {remove}  is removed :")
        else:
            print("SUBJECT NOT FOUND")
    elif choice == 6:
        subject_name = input("ENTER THE SUBJECT TO SHOW ATTENDANCE PERCENTAGE: ")
        P=0
        A=0
        if subject_name in subjects:
            for record in subjects[subject_name]:
                if record["status"] == "P":
                    P+=1
                else :
                    A+=1
            if A+P>0:
                PERCENTAGE = (P/(P+A))*100
                print(f"YOUR ATTENDANCE PERCENTAGE IS {PERCENTAGE}% ")
            else:
                print("NO ATTENDANCE RECORD FOUND")
        else:
            print("SUBJECT NOT FOUND")
    elif choice == 7:
        x=input("PRESS Y TO EXIT OR PRESS N TO CONTINUE TO APP")
        if x == "Y":
            print("EXIT")
            break
        else:
            print("EXIT")
            continue












