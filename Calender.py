import datetime
import calendar

while True:
    print("===== CALENDAR APP =====")
    print("\n1. Show today's date")
    print("2. Find day of a date")
    print("3. Find days between two dates")
    print("4. Show current month calendar")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice:"))
    except ValueError:
        print("Invalid input...")
        continue

    if choice == 1:
        today = datetime.date.today()
        print("Todays Date: ",today)
        print("-" * 30)

    elif choice == 2:
        date_txt = input("Enter date:")
        date = datetime.datetime.strptime(date_txt, "%Y-%m-%d")
        print("Todays Day: ",date.strftime("%A"))

    elif choice == 3:
        date1_txt = input("Enter date: ")
        date2_txt = input("Enter date: ")
        date1 = datetime.datetime.strptime(date1_txt,"%Y-%m-%d")
        date2 = datetime.datetime.strptime(date2_txt,"%Y-%m-%d")
        difference = (date2 - date1)
        print("Difference in days: ", difference.days)

    elif choice == 4:
        now = datetime.datetime.now()
        print("Current month Calendar: \n",calendar.month(now.year,now.month))

    elif choice == 5:
        print("Calender closed..")
        break

    else:
        print("Invalid Input...")